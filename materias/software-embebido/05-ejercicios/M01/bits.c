#include "bits.h"

/* A1: implementa las dos funciones (width entre 1 y 31) */
uint32_t field_write(uint32_t reg, unsigned pos, unsigned width, uint32_t val)
{
    (void)pos; (void)width; (void)val;
    return reg; /* TODO */
}

uint32_t field_read(uint32_t reg, unsigned pos, unsigned width)
{
    (void)reg; (void)pos; (void)width;
    return 0U; /* TODO */
}
