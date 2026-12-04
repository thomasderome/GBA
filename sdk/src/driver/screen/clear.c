#include "../../../include/driver.h"

__attribute__((section(".screen_driver")))
void dclear(u16 color)
{
    volatile u16 *hw_vram_addr = (volatile u16 *)VRAM; // Video RAM

    for (u16 i = 0 ; i < WIDTH * HEIGHT ; i++) {
        hw_vram_addr[i] = color;
    }
}
