.sect .init_hardware
.global _stack_init

_stack_init:
    // load address of stack
    ldr r13, =hw_wram_stack_addr
    ldr r13, [r13]

    // run main
    bl main

hw_wram_stack_addr:
    .long 0x03007F00