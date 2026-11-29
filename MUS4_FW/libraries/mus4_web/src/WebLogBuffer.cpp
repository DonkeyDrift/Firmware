#include "WebLogBuffer.h"

#ifdef ENABLE_WIFI_CONSOLE

#include "JsonUtil.h"
#include "WifiConsoleTypes.h"

#include <string.h>

// Compact entry for high-rate Serial1 telemetry (e.g. "T0:S0").  Kept in a
// separate ring buffer so that 500 Hz telemetry does not evict general web/
// serial/command logs from the shared 64-slot buffer.
struct Serial1WebLogEntry {
    uint32_t seq;
    unsigned long t;
    char line[16];
};

static const char* canonicalWebLogSource(const char* source)
{
    if (strcmp(source, "serial") == 0 || strcmp(source, "serial1") == 0) {
        return source;
    }
    return "web";
}

static WebLogEntry s_webLogEntries[WIFI_WEB_LOG_CAPACITY];
static Serial1WebLogEntry s_serial1LogEntries[SERIAL1_WEB_LOG_CAPACITY];
static uint32_t s_webLogSeq = 0;
static uint32_t s_webLogDropped = 0;
static uint16_t s_webLogHead = 0;
static uint16_t s_webLogCount = 0;
static uint8_t s_serial1LogHead = 0;
static uint8_t s_serial1LogCount = 0;
static WebLogSocketSink s_webLogSocketSink = nullptr;

// appendWebLog 会从 main loop（Serial1 遥测/SerialLineReader/Mus4Log）与
// wifi_web 任务（Web 控制台/OTA 处理）并发调用；seq 与环形指针的更新必须
// 互斥，否则两个任务互踩 head/count、seq 重复，/api/log 增量协议会丢行/重行
// （与 v1.10.17 修复的 wifiWebDataMux 跨任务同类问题）。条目的格式化与
// socket sink 回调放在临界区外，临界区只覆盖索引与槽位写入。
static portMUX_TYPE s_webLogMux = portMUX_INITIALIZER_UNLOCKED;

static void appendGeneralWebLog(const char* source, const String& line)
{
    const char* src = canonicalWebLogSource(source);
    WebLogEntry entry;
    entry.t = millis();
    snprintf(entry.source, sizeof(entry.source), "%s", src);
    snprintf(entry.line, sizeof(entry.line), "%s", line.c_str());
    portENTER_CRITICAL(&s_webLogMux);
    entry.seq = ++s_webLogSeq;
    s_webLogEntries[s_webLogHead] = entry;
    const uint32_t seq = entry.seq;
    const unsigned long t = entry.t;
    s_webLogHead = (s_webLogHead + 1) % WIFI_WEB_LOG_CAPACITY;
    if (s_webLogCount < WIFI_WEB_LOG_CAPACITY) {
        s_webLogCount++;
    } else {
        s_webLogDropped++;
    }
    portEXIT_CRITICAL(&s_webLogMux);
    if (s_webLogSocketSink) {
        s_webLogSocketSink(seq, t, src, entry.line);
    }
}

static void appendSerial1WebLog(const String& line)
{
    Serial1WebLogEntry entry;
    entry.t = millis();
    snprintf(entry.line, sizeof(entry.line), "%s", line.c_str());
    portENTER_CRITICAL(&s_webLogMux);
    entry.seq = ++s_webLogSeq;
    s_serial1LogEntries[s_serial1LogHead] = entry;
    const uint32_t seq = entry.seq;
    const unsigned long t = entry.t;
    s_serial1LogHead = (s_serial1LogHead + 1) % SERIAL1_WEB_LOG_CAPACITY;
    if (s_serial1LogCount < SERIAL1_WEB_LOG_CAPACITY) {
        s_serial1LogCount++;
    } else {
        s_webLogDropped++;
    }
    portEXIT_CRITICAL(&s_webLogMux);
    if (s_webLogSocketSink) {
        s_webLogSocketSink(seq, t, "serial1", entry.line);
    }
}

void webLogBufferInit()
{
    s_webLogSeq = 0;
    s_webLogDropped = 0;
    s_webLogHead = 0;
    s_webLogCount = 0;
    s_serial1LogHead = 0;
    s_serial1LogCount = 0;
    s_webLogSocketSink = nullptr;
    for (uint16_t i = 0; i < WIFI_WEB_LOG_CAPACITY; i++) {
        s_webLogEntries[i] = WebLogEntry{};
    }
    for (uint8_t i = 0; i < SERIAL1_WEB_LOG_CAPACITY; i++) {
        s_serial1LogEntries[i] = Serial1WebLogEntry{};
    }
}

void webLogBufferSetSocketSink(WebLogSocketSink sink)
{
    s_webLogSocketSink = sink;
}

void appendWebLog(const char* source, const String& line)
{
    if (strcmp(canonicalWebLogSource(source), "serial1") == 0) {
        appendSerial1WebLog(line);
    } else {
        appendGeneralWebLog(source, line);
    }
}

void appendWebLogLines(const char* source, const String& text)
{
    int start = 0;
    while (start < text.length()) {
        int end = text.indexOf('\n', start);
        if (end < 0) end = text.length();
        String line = text.substring(start, end);
        line.trim();
        if (line.length() > 0) appendWebLog(source, line);
        start = end + 1;
    }
}

uint32_t webLogBufferDropped()
{
    return s_webLogDropped;
}

static void appendGeneralEntryJson(String& response, WebLogEntry& entry, bool& first)
{
    if (!first) response += ',';
    first = false;
    response += "{\"seq\":";
    response += entry.seq;
    response += ",\"t\":";
    response += entry.t;
    response += ",\"src\":";
    appendJsonString(response, entry.source);
    response += ",\"line\":";
    appendJsonString(response, entry.line);
    response += '}';
}

static void appendSerial1EntryJson(String& response, Serial1WebLogEntry& entry, bool& first)
{
    if (!first) response += ',';
    first = false;
    response += "{\"seq\":";
    response += entry.seq;
    response += ",\"t\":";
    response += entry.t;
    response += ",\"src\":\"serial1\",\"line\":";
    appendJsonString(response, entry.line);
    response += '}';
}

void writeWebLogsJson(String& response, uint32_t since)
{
    // 先在临界区内取一致的索引快照，再在锁外遍历条目；条目内容在极端
    // 环绕竞争下仍可能读到半新半旧的一行（有 seq 去重兜底），但索引本身
    // 不再互踩。
    uint16_t genHead;
    uint16_t genCount;
    uint8_t s1Head;
    uint8_t s1Count;
    uint32_t dropped;
    portENTER_CRITICAL(&s_webLogMux);
    genHead = s_webLogHead;
    genCount = s_webLogCount;
    s1Head = s_serial1LogHead;
    s1Count = s_serial1LogCount;
    dropped = s_webLogDropped;
    portEXIT_CRITICAL(&s_webLogMux);

    response += "{\"dropped\":";
    response += dropped;
    response += ',';
    response += '"';
    response += "entries";
    response += '"';
    response += ':';
    response += '[';

    uint16_t genPos = 0;
    uint8_t s1Pos = 0;
    bool first = true;

    while (genPos < genCount || s1Pos < s1Count) {
        bool useGeneral;
        if (genPos >= genCount) {
            useGeneral = false;
        } else if (s1Pos >= s1Count) {
            useGeneral = true;
        } else {
            uint16_t genIdx = (genHead + WIFI_WEB_LOG_CAPACITY - genCount + genPos) % WIFI_WEB_LOG_CAPACITY;
            uint8_t s1Idx = (s1Head + SERIAL1_WEB_LOG_CAPACITY - s1Count + s1Pos) % SERIAL1_WEB_LOG_CAPACITY;
            useGeneral = s_webLogEntries[genIdx].seq <= s_serial1LogEntries[s1Idx].seq;
        }

        if (useGeneral) {
            uint16_t genIdx = (genHead + WIFI_WEB_LOG_CAPACITY - genCount + genPos) % WIFI_WEB_LOG_CAPACITY;
            WebLogEntry& entry = s_webLogEntries[genIdx];
            genPos++;
            if (entry.seq <= since) continue;
            appendGeneralEntryJson(response, entry, first);
        } else {
            uint8_t s1Idx = (s1Head + SERIAL1_WEB_LOG_CAPACITY - s1Count + s1Pos) % SERIAL1_WEB_LOG_CAPACITY;
            Serial1WebLogEntry& entry = s_serial1LogEntries[s1Idx];
            s1Pos++;
            if (entry.seq <= since) continue;
            appendSerial1EntryJson(response, entry, first);
        }
    }

    response += "]}";
}

#endif
