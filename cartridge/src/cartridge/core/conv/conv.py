from PIL import Image
from pathlib import Path
import click

class Asset_conv:
    def __init__(self, out: str, asset_input: str, width: int, height: int, margin: int, line_height: int):
        self.out = Path(out)
        self.width = width
        self.height = height
        self.margin = margin
        self.line_height = line_height
        self.asset_input = Image.open(asset_input, 'r')

    def run_conv(self):
        bitmap = []
        size = 0
        data = 0
        for y in range(self.margin, self.asset_input.height - 1, self.height + self.margin):
            for x in range(self.margin, self.asset_input.width - 1, self.width + self.margin):
                crop = self.asset_input.crop((x, y, x + self.width, y + self.height)).convert("L")
                for pixel in crop.getdata():
                    if size >= 32:
                        bitmap.append(data)
                        data = 0
                        size = 0

                    if pixel == 0: data = (data << 1) + 1
                    else: data = (data << 1) + 0
                    size += 1

        if size > 0: bitmap.append(data)
        self.gen_file(bitmap)

    def gen_file(self, bitmap: list[int]):
        data = ','.join(hex(hex_c) for hex_c in bitmap)
        file_content = f"""#include "../include/font.h"

const struct gba_font_s {Path(self.asset_input.filename).stem} = {{
    .font_name="{Path(self.asset_input.filename).stem}",
    .type={0},
    .mono={{
        .bitmap=(const u32[]){{
            {data}
        }},
        .width={self.width},
        .height={self.height},
        .count={int((len(bitmap) * 32) // (self.width * self.height))}
    }}
}};
"""
        with open(self.out, "w+") as f:
            f.write(file_content)