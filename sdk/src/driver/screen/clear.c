#include "../../../include/driver.h"

__attribute__((section(".screen_driver")))
void dclear(u16 color)
{
    volatile u16 *hw_vram_addr = (void*)0x06000000; // Video RAM

    for (u16 i ; i < 240*160 ; i++) {
        hw_vram_addr[i] = color;
    }
}
