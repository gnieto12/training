#ifndef BITS_H
#define BITS_H
#include <stdint.h>
#define BIT_SET(reg, n)   ((reg) |=  (1U << (n)))
#define BIT_CLR(reg, n)   ((reg) &= ~(1U << (n)))
#define BIT_TGL(reg, n)   ((reg) ^=  (1U << (n)))
#define BIT_READ(reg, n)  (((reg) >> (n)) & 1U)
uint32_t field_write(uint32_t reg, unsigned pos, unsigned width, uint32_t val);
uint32_t field_read (uint32_t reg, unsigned pos, unsigned width);
#endif
