TARGET = bootstrap.gba
NAME_HEADER = red_screen

SRC = red_screen.S
CARTRIDGE = uv run /home/thomas/Desktop/code/epitech/GBA/cartridge/src/cartridge/cartridge.py

build:
	arm-none-eabi-gcc -mcpu=arm7tdmi -mlittle-endian -nostdlib -T gba.ld -o $(TARGET).elf $(SRC)
	arm-none-eabi-objcopy -O binary $(TARGET).elf $(TARGET).bin
	$(CARTRIDGE) hdr gen -b $(TARGET).bin -o $(TARGET) -n $(NAME_HEADER)

emu: build
	$(CARTRIDGE) emu $(TARGET)

clean:
	rm -rf *.elf *.bin

fclean: clean
	rm -rf $(TARGET)

re: fclean build