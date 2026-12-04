#include "../../../include/driver.h"

__attribute__((section(".screen_driver")))
void dinit(void)
{
    volatile u16 *hw_lcd_dispcnt_addr = (volatile u16 *)0x04000000; // LCD controller
    u16 dispcnt_config = 0x0403; // LCD configuration

    *hw_lcd_dispcnt_addr = dispcnt_config; // apply config
}