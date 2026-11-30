#include "bits.h"
uint32_t field_write(uint32_t reg, unsigned pos, unsigned width, uint32_t val)
{
    const uint32_t mask = ((1U << width) - 1U);
    return (reg & ~(mask << pos)) | ((val & mask) << pos);
}
uint32_t field_read(uint32_t reg, unsigned pos, unsigned width)
{
    return (reg >> pos) & ((1U << width) - 1U);
}
