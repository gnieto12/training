#ifndef BITS_H
#define BITS_H
#include <stdint.h>

/* B1: completa las macros */
#define BIT_SET(reg, n)   /* TODO */
#define BIT_CLR(reg, n)   /* TODO */
#define BIT_TGL(reg, n)   /* TODO */
#define BIT_READ(reg, n)  /* TODO: devuelve 0U o 1U */

/* A1 */
uint32_t field_write(uint32_t reg, unsigned pos, unsigned width, uint32_t val);
uint32_t field_read (uint32_t reg, unsigned pos, unsigned width);

#endif
