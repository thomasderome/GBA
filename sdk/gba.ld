/* custom linker script in order to generate a GameBoyAdvance binary */
OUTPUT_FORMAT("elf32-littlearm", "elf32-bigarm", "elf32-littlearm")
OUTPUT_ARCH(arm)
ENTRY(_stack_init)
/* address only the cartridge memory area
 * @notes:
 * - skip the cartridge header
 * - other memory area will be cover soon.. */
MEMORY {
 rom (rx) : ORIGIN = 0x080000c0, LENGTH = 32M
 stack (rwx) : ORIGIN = 0x03000000, LENGTH = 32K
 vram (rwx): ORIGIN = 0x06000000, LENGTH = 96K
 lcd_controller (rwx): ORIGIN = 0x04000000, LENGTH = 1K
}
/* aggressively keep code binary and force it to be located at the start of the ROM 
*/
SECTIONS {
 .text : {
    KEEP(*(.init_hardware));
     __text_start = . ;
    KEEP(*(.text));
     __text_stop = . ;
 } > rom
 __text_size = SIZEOF(.text);
 .rodata : {
    KEEP(*(.rodata));
 } > rom
}
