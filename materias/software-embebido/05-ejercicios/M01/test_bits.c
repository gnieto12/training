#include <assert.h>
#include <stdio.h>
#include "bits.h"

int main(void)
{
    uint32_t r = 0U;
    BIT_SET(r, 3);            assert(r == 0x8U);
    BIT_SET(r, 31);           assert(r == 0x80000008U);
    BIT_CLR(r, 3);            assert(r == 0x80000000U);
    BIT_TGL(r, 0);            assert(r == 0x80000001U);
    assert(BIT_READ(r, 31) == 1U);
    assert(BIT_READ(r, 30) == 0U);

    assert(field_write(0xFFFFFFFFU, 4, 4, 0x0U) == 0xFFFFFF0FU);
    assert(field_write(0x00000000U, 8, 3, 0x5U) == 0x00000500U);
    assert(field_write(0x00000000U, 8, 3, 0xFU) == 0x00000700U); /* val recortado al ancho */
    assert(field_read (0x00000500U, 8, 3)       == 0x5U);
    /* TODO A1: MODER, pin 5 → salida (01) partiendo de 0xFFFFFFFF */

    puts("M01: todos los tests OK");
    return 0;
}
