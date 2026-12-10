#include "../../../include/driver.h"

__attribute__((section(".screen_driver")))
void drect(i16 x1, i16 y1, i16 x2, i16 y2, u16 color) {
    for (int i = x1; i <= x2; i++) {
        for (int j = y1; j <= y2; j++) {
            dpixel(i, j, color);
        }
    }
}