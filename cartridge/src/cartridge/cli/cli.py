from cli.modules.hdr import hdr
from cli.modules.build import build_arg
from cli.modules.emu import emu
import click

@click.group()
def cli():
    """Manager global"""
    pass

cli.add_command(hdr)
cli.add_command(build_arg)
cli.add_command(emu)