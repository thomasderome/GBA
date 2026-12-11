#include "../../../include/driver.h"

void dpixel(int x, int y, u16 color)
{
    volatile u16 *vram = (volatile u16 *)VRAM;

    vram[y * HEIGHT + x] = color;
}

int dgetpixel(int x, int y)
{
    volatile u16 *vram = (volatile u16 *)VRAM;

    return vram[y * HEIGHT + x];
}