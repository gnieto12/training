# M01 · C para sistemas embebidos

## 1. Idea clave
En embebido, C se usa para **hablar con el hardware**. Los periféricos son direcciones de memoria y cada bit de un registro activa algo. Hacen falta tres cosas: tipos de tamaño exacto (`stdint.h`), operaciones de bits que no toquen lo que no se debe, y `volatile` para que el compilador no "optimice" accesos que tienen efectos reales.

## 2. Conceptos

### 2.1 Tipos de ancho fijo
`int` puede medir 16 o 32 bits según la arquitectura, pero un registro mide exactamente 32. Por eso se usa `<stdint.h>`:

| Tipo | Bits | Uso típico |
|---|---|---|
| `uint8_t` / `int8_t` | 8 | bytes de protocolo, buffers |
| `uint16_t` | 16 | muestras de ADC, registros de periféricos de 16 bits |
| `uint32_t` | 32 | registros de Cortex-M, contadores |
| `bool` (`<stdbool.h>`) | — | flags lógicos |

- Las constantes de máscara llevan sufijo **`U`** (`1U << 31`). `1 << 31` desplaza un `int` con signo hasta el bit de signo, lo que es **comportamiento indefinido**.
- **Promoción entera**: en las operaciones, `uint8_t` y `uint16_t` se convierten a `int`. Ejemplo: `uint8_t a = 0x0F; ~a` vale `0xFFFFFFF0` (un `int`), no `0xF0`. Si se compara o se guarda, hay que hacer un cast: `(uint8_t)~a`.

### 2.2 Operaciones de bits (las cuatro básicas)
| Operación | Expresión | Por qué funciona |
|---|---|---|
| Poner a 1 el bit n | `reg |= (1U << n);` | OR con 1 fuerza 1; OR con 0 no cambia nada |
| Poner a 0 el bit n | `reg &= ~(1U << n);` | AND con 0 fuerza 0; AND con 1 no cambia nada |
| Conmutar el bit n | `reg ^= (1U << n);` | XOR con 1 invierte; XOR con 0 no cambia nada |
| Leer el bit n | `(reg >> n) & 1U` o `(reg & (1U << n)) != 0U` | Aísla el bit |

**Campos de varios bits** (p. ej. 2 bits por pin en `MODER`): primero se ponen a 0 y luego se escribe el valor.
```c
#define FIELD_MASK(width)  ((1U << (width)) - 1U)
reg = (reg & ~(FIELD_MASK(w) << pos)) | ((val & FIELD_MASK(w)) << pos);
```
(Con `w = 32` el desplazamiento también es indefinido; en la práctica los campos son más estrechos.)

### 2.3 Registros mapeados en memoria
Un periférico ocupa direcciones fijas. Para escribir en él se convierte la dirección en un puntero a `volatile`:
```c
#define GPIOA_BASE   0x50000000U                 /* ilustrativo: comprobar en el reference manual */
#define GPIOA_ODR    (*(volatile uint32_t *)(GPIOA_BASE + 0x14U))
GPIOA_ODR |= (1U << 5);                           /* PA5 = 1 */
```
El estilo CMSIS (el que usan los headers de ST) agrupa todos los registros en una `struct` con el mismo orden que en memoria:
```c
typedef struct {
    volatile uint32_t MODER;   /* 0x00 modo de cada pin (2 bits/pin) */
    volatile uint32_t OTYPER;  /* 0x04 */
    volatile uint32_t OSPEEDR; /* 0x08 */
    volatile uint32_t PUPDR;   /* 0x0C */
    volatile uint32_t IDR;     /* 0x10 lectura de entradas */
    volatile uint32_t ODR;     /* 0x14 salida */
    volatile uint32_t BSRR;    /* 0x18 set/reset atómico */
} GPIO_TypeDef;
#define GPIOA ((GPIO_TypeDef *)GPIOA_BASE)
GPIOA->ODR ^= (1U << 5);
```

### 2.4 `volatile`: qué hace y qué no
**Qué hace:** obliga al compilador a ejecutar **cada** lectura y escritura en memoria, en el orden del programa, sin guardar el valor en un registro ni eliminar accesos que parecen inútiles.

**Cuándo usarlo:**
1. Registros de hardware (su valor cambia solo, o escribir tiene efectos).
2. Variables compartidas entre una ISR y el código principal.
3. Variables modificadas por el DMA u otro maestro del bus.

**Qué NO hace:**
- **No hace atómica** la operación: `x++` sigue siendo leer-modificar-escribir y una ISR puede colarse en medio.
- **No ordena** los accesos a memoria no volátil que la rodean ni sustituye a las barreras (`__DMB()`).
- **No resuelve la coherencia de caché** con DMA (eso lo sabías en el diagnóstico, P10).

Ejemplo clásico de fallo sin `volatile`:
```c
bool flag = false;               /* ¡falta volatile! */
void EXTI_IRQHandler(void) { flag = true; }
int main(void) {
    while (!flag) { }            /* con -O2 el compilador puede leer flag una vez y quedarse en un bucle infinito */
}
```

### 2.5 `const`, `static` y `const volatile`
- `const` en datos globales → normalmente van a **flash** (.rodata) y no gastan RAM. Es útil para tablas.
- `static` en una función → la variable persiste entre llamadas (está en .data/.bss, no en la pila). `static` a nivel de archivo → visibilidad privada del módulo (encapsulación en C).
- `const volatile` → registro de solo lectura que cambia solo (p. ej. un registro de estado): no puedo escribirlo, pero se relee siempre.

### 2.6 Leer-modificar-escribir (RMW) y registros atómicos
`GPIOA->ODR |= mask;` son tres pasos: leer, hacer el OR y escribir. Si una ISR modifica el mismo registro entre medias, **se pierde su cambio**. Los STM32 tienen **`BSRR`**: escribir un 1 en los bits 0–15 pone a 1 el pin, y en los bits 16–31 lo pone a 0, en **una sola escritura** y sin leer:
```c
GPIOA->BSRR = (1U << 5);         /* PA5 = 1, atómico */
GPIOA->BSRR = (1U << (5 + 16));  /* PA5 = 0, atómico */
```

### 2.7 Endianness (brevemente)
Cortex-M trabaja normalmente en **little-endian**: el byte menos significativo está en la dirección más baja. Importa al serializar tramas: para enviar un `uint32_t` por UART, mejor hacerlo byte a byte con desplazamientos que hacer un cast del puntero.

## 3. Ejemplo resuelto: PA5 como salida y LED intermitente
`MODER` usa 2 bits por pin; el pin 5 ocupa los bits 11:10. Para "salida" se escribe `01`.
```c
#include <stdint.h>
/* (habilitar antes el reloj de GPIOA en RCC: se ve en M04) */
GPIOA->MODER = (GPIOA->MODER & ~(3U << (5U * 2U)))   /* bits 11:10 = 00 */
             | (1U << (5U * 2U));                      /* bits 11:10 = 01 → salida */
for (;;) {
    GPIOA->BSRR = (1U << 5);          /* encender */
    delay();
    GPIOA->BSRR = (1U << (5 + 16));   /* apagar */
    delay();
}
```
Por qué así: se usa máscara y no asignación directa para no romper la configuración de los otros 15 pines, y `BSRR` para que el cambio sea atómico frente a las ISR.

## 4. Errores típicos
| Error | Consecuencia | Solución |
|---|---|---|
| `REG = (1U << 5);` | Pone a 0 todos los demás bits | `|=` o máscara de campo |
| `1 << 31` | Comportamiento indefinido (desplazamiento al bit de signo) | `1U << 31` |
| `if (reg & 0x4 == 0)` | `==` tiene más precedencia que `&`, así que evalúa `reg & (0x4 == 0)` → siempre 0 | `if ((reg & 0x4U) == 0U)` |
| Flag de ISR sin `volatile` | Bucle infinito con optimización | `volatile bool flag;` |
| Creer que `volatile` = atómico | Condiciones de carrera esporádicas | Sección crítica, `BSRR`, instrucciones atómicas |
| `~` sobre `uint8_t` | Resultado de 32 bits por la promoción | Cast `(uint8_t)~x` |

## 5. Conexión
- M02/M04: esas direcciones salen del mapa de memoria y del reference manual.
- M07: `volatile` + sección crítica = datos compartidos con ISR. Ya dominas la parte de concurrencia (P9); aquí añades la de compilador.
- M11: MISRA C prohíbe muchos de los errores típicos de arriba (desplazamientos con signo, mezcla de tipos implícita).
- Mi trabajo: la misma lógica de máscaras aparece en el parseo de tramas binarias de protocolos (offloading, sensores).

## 6. Para profundizar
- Curso de Samek: lecciones sobre variables y punteros, operadores de bits y "volatile" (ver `03-recursos.md`).
- Making Embedded Systems, capítulos sobre E/S y periféricos.
