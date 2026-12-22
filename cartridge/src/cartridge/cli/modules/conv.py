import click
from core.conv.conv import Asset_conv

@click.command(name="conv", help="Convert assets img into c file")
@click.option("-o", "--output", "out", required=True, type=click.Path(exists=False), help="generated C file")
@click.option("-w", "--width", required=True, type=int, help="width size of char in pixel")
@click.option("-H", "--height", required=True, type=int, help="height size of char in pixel")
@click.option("-p", "--margin", "margin", required=True, type=int, help="margin between char in pixel")
@click.option("-l", "--line-height", "line_height", required=True, type=int, help="virtual alignment line height in pixel")
@click.argument("ASSET_PATH", type=click.Path(exists=True))
@click.help_option("-h", "--help", help="Show this message and exit.")
def conv(out: str, width: int, height: int, margin: int, line_height: int, asset_path: str):
    Asset_conv(out, asset_path, width, height, margin, line_height).run_conv()