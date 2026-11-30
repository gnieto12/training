# Test M01 · C para embebido

8 preguntas · superado con ≥ 7/8 (80 %+). Anota la nota en `progreso.md`.

1. `uint32_t r = 0xFF; r &= ~(1U << 3);` ¿Cuánto vale `r`? a) `0xF7` b) `0x08` c) `0xFFFFFFF7`
2. ¿Cuál es la forma correcta de leer el bit 7 como 0 o 1? a) `reg & (1U<<7)` b) `(reg >> 7) & 1U` c) `reg >> 7`
3. ¿Por qué es peligroso `#define MSB (1 << 31)`? a) Ocupa 64 bits b) Desplaza un `int` con signo al bit de signo (comportamiento indefinido) c) No compila
4. `volatile uint32_t x; x++;` desde `main` y desde una ISR. ¿Es seguro? a) Sí, `volatile` lo hace atómico b) No: es leer-modificar-escribir y una ISR puede colarse en medio c) Sí, si `x` es global
5. Para cambiar solo el campo de 2 bits del pin 9 en `MODER` al valor `10b`: a) `MODER |= 2U << 18` b) `MODER = (MODER & ~(3U<<18)) | (2U<<18)` c) `MODER ^= 3U << 18`
6. ¿Dónde se ubica normalmente `const uint8_t tabla[512] = {...};` en un MCU? a) En la pila b) En RAM (.data) c) En flash (.rodata)
7. `if (status & 0x80 == 0)`: ¿qué evalúa realmente? a) `(status & 0x80) == 0` b) `status & (0x80 == 0)` → siempre 0 c) Error de compilación
8. ¿Qué ventaja tiene escribir en `BSRR` frente a `ODR |= mask`? a) Es más rápido de escribir en C b) Pone los pines a 1 o a 0 en una sola escritura sin leer, así que no hay carrera con ISR c) Consume menos energía

<details><summary>Respuestas</summary>

1 a: `0xFF & 0xFFFFFFF7` = `0xF7` · 2 b · 3 b · 4 b · 5 b (el pin 9 empieza en el bit 18) · 6 c · 7 b · 8 b

</details>
