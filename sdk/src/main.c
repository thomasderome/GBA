#include "../include/driver.h"

void main(u32 r0, u32 r1, u32 r2, u32 r3)
{
    (void)r0;
    (void)r1;
    (void)r2;
    (void)r3;
    dinit();
    dclear(C_WHITE);
    drect(1, 1, 100, 100, C_BLUE);
    while (true) {
        ;
    }
}