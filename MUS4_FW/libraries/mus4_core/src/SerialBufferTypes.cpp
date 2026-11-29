#include "SerialBufferTypes.h"

// 所有 SerialBuf 计数共用一把短临界区锁。临界区只覆盖两个 uint32_t 的
// 读改写，不包含命令解析、网络/文件 IO 或任何控制输出。
static portMUX_TYPE s_serialBufStatsMux = portMUX_INITIALIZER_UNLOCKED;

void serialBufIncrementFrames(SerialBuf& sb)
{
    portENTER_CRITICAL(&s_serialBufStatsMux);
    sb.frames++;
    portEXIT_CRITICAL(&s_serialBufStatsMux);
}

void serialBufIncrementErrors(SerialBuf& sb)
{
    portENTER_CRITICAL(&s_serialBufStatsMux);
    sb.errors++;
    portEXIT_CRITICAL(&s_serialBufStatsMux);
}

SerialBufStats serialBufSnapshot(const SerialBuf& sb)
{
    SerialBufStats stats;
    portENTER_CRITICAL(&s_serialBufStatsMux);
    stats.frames = sb.frames;
    stats.errors = sb.errors;
    portEXIT_CRITICAL(&s_serialBufStatsMux);
    return stats;
}
