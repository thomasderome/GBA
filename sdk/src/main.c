#include "../include/driver.h"

__attribute__((section(".main_function")))
void main(u32 r0, u32 r1, u32 r2, u32 r3)
{
    (void)r0;
    (void)r1;
    (void)r2;
    (void)r3;
    dinit();
    while (true) {
        dclear(C_WHITE);
    }
}