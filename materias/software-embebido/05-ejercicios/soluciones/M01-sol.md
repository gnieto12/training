# Soluciones M01

> Ábrelas solo después de intentarlo. El código completo está en `soluciones/M01/`.

## B1
```c
#define BIT_SET(reg, n)   ((reg) |=  (1U << (n)))
#define BIT_CLR(reg, n)   ((reg) &= ~(1U << (n)))
#define BIT_TGL(reg, n)   ((reg) ^=  (1U << (n)))
#define BIT_READ(reg, n)  (((reg) >> (n)) & 1U)
```
Los paréntesis en `(n)` y `(reg)` evitan sorpresas con argumentos como `a + 1`. El `1U` evita el comportamiento indefinido con `n = 31`.

## B2
- (a) `0xF0 | 0x02` = **`0x000000F2`**
- (b) `~(0xF << 4)` = `0xFFFFFF0F` → `0xF2 & 0xFFFFFF0F` = **`0x00000002`**
- (c) `0x02 ^ 0x03` = **`0x00000001`**
- (d) Con el cast: `(uint8_t)0xFFFFFFF0` = `0xF0` → **1**. Sin el cast, `~b` es el `int` `0xFFFFFFF0` (−16) ≠ `0xF0` → **0**. Es la promoción entera.

## B3
1. **Sí**: memoria escrita por el DMA. Si no es `volatile`, el compilador puede reutilizar valores leídos antes. (En un Cortex-M7 con caché, además, hay que invalidarla; `volatile` no basta.)
2. **No**: es local y nadie más la toca.
3. **Sí**: compartida con una ISR.
4. **No**: es constante y vive en flash.
5. **Sí, y está mal declarada**: debería ser `volatile uint32_t *const` (o `const volatile` si es de solo lectura). Sin `volatile`, un bucle `while (*STATUS & ...)` puede quedarse congelado.

## A1
```c
uint32_t field_write(uint32_t reg, unsigned pos, unsigned width, uint32_t val)
{
    const uint32_t mask = ((1U << width) - 1U);
    return (reg & ~(mask << pos)) | ((val & mask) << pos);
}
uint32_t field_read(uint32_t reg, unsigned pos, unsigned width)
{
    return (reg >> pos) & ((1U << width) - 1U);
}
/* Test MODER pin 5 → 01 */
assert(field_write(0xFFFFFFFFU, 10, 2, 0x1U) == 0xFFFFF7FFU);
```

## A2
`ODR ^= (1U<<5)` se compila como **LDR** (leer ODR) → **EOR** → **STR** (escribir). Si la interrupción entra **entre el LDR y el STR**, la ISR lee ODR, pone a 1 el bit 6 y escribe. Al volver, `main` escribe su copia antigua (con el bit 6 a 0) y **borra el cambio de la ISR**. `BSRR` no se lee: una única escritura dice "pon a 1 o a 0 estos bits" y el hardware toca solo esos, así que no hay ventana de carrera.

## R · Los 5 errores
1. **`UART_SR` sin `volatile`**: el bucle de `uart_putc` puede leer el registro una sola vez y colgarse. → `(*(volatile uint32_t *)0x40013800U)`.
2. **Precedencia**: `UART_SR & 1U << SR_RXNE == 0` se evalúa como `UART_SR & ((1U << 5) == 0)` → `UART_SR & 0` → siempre 0, así que nunca retorna. → `if ((UART_SR & (1U << SR_RXNE)) == 0U) return;`
3. **`ERR_FLAG (1 << 31)`**: desplazamiento al bit de signo de un `int` → comportamiento indefinido. → `(1U << 31)`.
4. **Desbordamiento del buffer**: se escribe en `rx_buf[rx_head++]` **antes** de comprobar, y la comprobación es `> 16`, así que se llega a escribir `rx_buf[16]` (fuera del array). → comprobar `if (rx_head >= sizeof rx_buf)` **antes** de escribir.
5. **Variables compartidas sin `volatile`**: `rx_overflow` y `rx_head` (y en rigor `rx_buf`) se leen desde `main`. → `volatile`. Además, si `main` consume del buffer, el índice compartido necesita una sección crítica o un buffer circular con índices de un solo escritor (M06/M07).

Versión corregida: `soluciones/M01/uart_fixed.c`.
