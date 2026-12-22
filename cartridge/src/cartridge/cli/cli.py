from cli.modules.hdr import hdr
from cli.modules.build import build_arg
from cli.modules.emu import emu
from cli.modules.conv import conv
import click

@click.group()
def cli():
    """Manager global"""
    pass

cli.add_command(hdr)
cli.add_command(build_arg)
cli.add_command(emu)
cli.add_command(conv)