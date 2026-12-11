TARGET = bootstrap.gba
NAME_HEADER = red_screen

SRC = src/init.S \
	$(shell find src/ -name "*.c")
CARTRIDGE = uv run /home/thomas/Desktop/code/epitech/GBA/cartridge/src/cartridge/cartridge.py

build:
	arm-none-eabi-gcc -mcpu=arm7tdmi -mlittle-endian -nostdlib -T gba.ld -o $(TARGET).elf $(SRC)
	arm-none-eabi-objcopy -O binary $(TARGET).elf $(TARGET).bin
	$(CARTRIDGE) hdr gen -b $(TARGET).bin -o $(TARGET) -n $(NAME_HEADER)

debug:
	arm-none-eabi-gcc -mcpu=arm7tdmi -Wl,-Map=gba.map -Wl,--print-memory-usage -nostdlib -T gba.ld -o $(TARGET).elf $(SRC) -Iinclude/

emu: build
	$(CARTRIDGE) emu --rom $(TARGET) -s
	rm -rf saves

clean:
	rm -rf *.elf *.bin saves

fclean: clean
	rm -rf $(TARGET)

re: fclean build