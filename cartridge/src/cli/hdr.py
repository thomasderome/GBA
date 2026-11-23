import click
from ..core.hdr.dumper import dumper_render

@hdr.command()
@click.argument("dump")
@click.argument("gba_path")
def dumper(gba_path: str):
    dumper_render(gba_path)