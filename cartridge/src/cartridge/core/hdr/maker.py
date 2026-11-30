class Card_maker:
    def __init__(self, binary: str, output_path: str):
        self.binary = open(binary, "rb")
        self.output_file = open(output_path, "wb+")
        self.header = bytearray(b"\x2e\x00\x00\xea$\xff\xaeQi\x9a\xa2!=\x84\x82\n\x84\xe4\t\xad\x11$\x8b\x98\xc0\x81\x7f!\xa3R\xbe\x19\x93\t\xce \x10FJJ\xf8\'1\xecX\xc7\xe83\x82\xe3\xce\xbf\x85\xf4\xdf\x94\xceK\t\xc1\x94V\x8a\xc0\x13r\xa7\xfc\x9f\x84Ms\xa3\xca\x9aaX\x97\xa3\'\xfc\x03\x98v#\x1d\xc7a\x03\x04\xaeV\xbf8\x84\x00@\xa7\x0e\xfd\xffR\xfe\x03o\x950\xf1\x97\xfb\xc0\x85`\xd6\x80%\xa9c\xbe\x03\x01N8\xe2\xf9\xa24\xff\xbb>\x03Dx\x00\x90\xcb\x88\x11:\x94e\xc0|c\x87\xf0<\xaf\xd6%\xe4\x8b8\n\xacr!\xd4\xf8\x07\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00BCCF01\x96\x00\x00\x00\x00\x00\x00\x00\x00\x00\x01g\x00\x00")

    def _write_header(self, offset: int, data: bytes): self.header[offset:offset+len(data)] = data

    def calcul_checksum(self) -> bytes:
        bytes_file = self.header[0xA0 : 0xBD]
        chk = 0
        for b in bytes_file:
            chk = (chk - b) & 0xFF
        return int.to_bytes((chk - 0x19) & 0xFF)

    def create(self, rom_name: str):
        name = rom_name.encode("ascii")
        self._write_header(160, name)
        self._write_header(189, self.calcul_checksum())
        self.output_file.write(self.header)
        self.output_file.write(self.binary.read())
