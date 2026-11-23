import click

def decoder_ascii(func) -> str:
    def wrapper(*args, **kwargs) -> str:
        result = func(*args, **kwargs).decode("ascii")
        return result

    return wrapper

class Card_dumper:
    def __init__(self, path: str):
        self.file = open(path, "rb")

    def _get_data(self, offset: int, size: int)  -> bytes:
        self.file.seek(offset)
        data = self.file.read(size)
        return data

    def get_enty(self) -> bytes: return self._get_data(0, 4)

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

    def get_reserved_area(self) -> bytes: return self._get_data(180, 7)

    def get_software_version(self) -> bytes: return self._get_data(188, 1)

    def get_checksum(self) -> bytes: return self._get_data(189, 1)

    def __exit__(self, exc_type, exc, tb):
        self.file.close()

def dumper_render(path: str):
    print("")