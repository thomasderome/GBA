def decoder_ascii(func) -> str:
    def wrapper(*args, **kwargs) -> str:
        result = func(*args, **kwargs).decode("ascii")
        return result

    return wrapper

class Card_dumper:
    def __init__(self, path: str):
        self.file = open(path, "rb")

        self.region_mapper = {
            "J": "Japan",
            "E": "USA/English",
            "P": "Europe/Elsewhere",
            "D": "German",
            "F": "French",
            "I": "Italian",
            "S": "Spanish",
        }

        self.game_type = {
            "A": "Normal game (2001-2003)",
            "B": "Normal game (2003+)",
            "C": "Normal game (unused/newer)",
            "F": "Classic NES / Famicom Series",
            "K": "Acceleration sensor (Yoshi / Koro Koro)",
            "P": "e-Reader / NDS PassMe",
            "R": "Rumble + gyro sensor (WarioWare Twisted)",
            "U": "RTC + solar sensor (Boktai 1 & 2)",
            "V": "Rumble (Drill Dozer)",
        }

        self.logo_verif = b"$\xff\xaeQi\x9a\xa2!=\x84\x82\n\x84\xe4\t\xad\x11$\x8b\x98\xc0\x81\x7f!\xa3R\xbe\x19\x93\t\xce \x10FJJ\xf8'1\xecX\xc7\xe83\x82\xe3\xce\xbf\x85\xf4\xdf\x94\xceK\t\xc1\x94V\x8a\xc0\x13r\xa7\xfc\x9f\x84Ms\xa3\xca\x9aaX\x97\xa3'\xfc\x03\x98v#\x1d\xc7a\x03\x04\xaeV\xbf8\x84\x00@\xa7\x0e\xfd\xffR\xfe\x03o\x950\xf1\x97\xfb\xc0\x85`\xd6\x80%\xa9c\xbe\x03\x01N8\xe2\xf9\xa24\xff\xbb>\x03Dx\x00\x90\xcb\x88\x11:\x94e\xc0|c\x87\xf0<\xaf\xd6%\xe4\x8b8\n\xacr!\xd4\xf8\x07"

    def _get_data(self, offset: int, size: int)  -> bytes:
        self.file.seek(offset)
        data = self.file.read(size)
        return data

    def get_rom_entry(self) -> bytes: return self._get_data(0, 4)

    def get_nitendo_logo(self) -> bytes: return self._get_data(4, 156)

    @decoder_ascii
    def get_name(self) -> bytes: return self._get_data(160, 12)
    
    @decoder_ascii
    def get_game_code(self) -> bytes: return self._get_data(172, 4)
    
    @decoder_ascii
    def get_maker_code(self) -> bytes: return self._get_data(176, 2)

    def get_fixed_value(self) -> bytes: return self._get_data(177, 1)

    def get_main_unit_code(self) -> bytes: return self._get_data(178, 1)

    def get_device_type(self) -> bytes: return self._get_data(179, 1)

    def get_reserved_area1(self) -> bytes: return self._get_data(180, 7)
    def get_reserved_area2(self) -> bytes: return self._get_data(190, 2)

    def get_software_version(self) -> bytes: return self._get_data(188, 1)

    def get_checksum(self) -> bytes: return self._get_data(189, 1)

    def calcul_checksum(self) -> int:
        bytes_file = self._get_data(0xA0, 0x1D)
        chk = 0
        for b in bytes_file:
            chk = (chk - b) & 0xFF
        return (chk - 0x19) & 0xFF

    def __exit__(self, exc_type, exc, tb):
        self.file.close()

    def __str__(self):
        entry_code = int.from_bytes(self.get_rom_entry(), 'little')
        game_code = self.get_game_code()
        checksum_calulate = self.calcul_checksum()
        checksum = int.from_bytes(self.get_checksum())
        result = f"""{self.file.name}
├── entry
│   ├── valid: {"nop"}
│   ├── raw: {hex(entry_code)}
│   └── opcode: {"nop"}
├── nintendo logo:
│   ├── status: {"valid" if self.get_nitendo_logo() == self.logo_verif else "invalid"}
│   └── debugging: {"enable" if ((int.from_bytes(self.logo_verif) >> 24) & 0xFF) == 0x5A else "disabled"}
├── game title: {self.get_name()}
├── game code:
│   ├── code: {game_code}
│   ├── date: {self.game_type[game_code[0]]}
│   └── language: {self.region_mapper[game_code[3]]}
├── marker code:
│   ├── id: {self.get_maker_code()}
│   └── developer: {"Nitendo" if self.get_maker_code() == "01" else "Unknow"}
├── fixed value: valid ({self.get_fixed_value().hex(" ")}h)
├── unit code: {self.get_main_unit_code().hex(" ")}h
├── device type: {self.get_device_type().hex(" ")}h
├── reserved: {"nop"}
├── software_ver: {self.get_software_version().hex(" ")}h
└── checksum:
    ├── valid: {"valid" if checksum_calulate == checksum else "invalid"}
    ├── rom: {checksum}
    └── our: {checksum_calulate}
"""
        return result