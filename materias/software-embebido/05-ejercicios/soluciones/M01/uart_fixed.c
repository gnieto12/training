#include <stdint.h>
#include <stdbool.h>
#define UART_SR   (*(volatile uint32_t *)0x40013800U)
#define UART_DR   (*(volatile uint32_t *)0x40013804U)
#define SR_RXNE   5U
#define SR_TXE    7U
#define ERR_FLAG  (1U << 31)
#define RX_SIZE   16U

volatile bool    rx_overflow;
volatile uint8_t rx_buf[RX_SIZE];
volatile uint8_t rx_head;

void USART1_IRQHandler(void)
{
    if ((UART_SR & (1U << SR_RXNE)) == 0U) { return; }
    uint8_t c = (uint8_t)UART_DR;          /* leer DR limpia RXNE */
    if (rx_head >= RX_SIZE) { rx_overflow = true; rx_head = 0U; }
    rx_buf[rx_head] = c;
    rx_head++;
}

void uart_putc(uint8_t c)
{
    while ((UART_SR & (1U << SR_TXE)) == 0U) { }
    UART_DR = c;
}
