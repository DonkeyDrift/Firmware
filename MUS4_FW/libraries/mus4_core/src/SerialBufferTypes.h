#pragma once
#include <Arduino.h>

struct SerialBuf { char buf[256]; uint16_t len; uint32_t frames; uint32_t errors; bool overflow; };

// SerialBuf 的帧/错误计数可能由主 loop 与 wifi_web 任务并发更新
// （wifiConsoleBuf）。统一通过这些 helper 做原子自增与一致快照，避免丢计数。
struct SerialBufStats { uint32_t frames; uint32_t errors; };
void serialBufIncrementFrames(SerialBuf& sb);
void serialBufIncrementErrors(SerialBuf& sb);
SerialBufStats serialBufSnapshot(const SerialBuf& sb);
