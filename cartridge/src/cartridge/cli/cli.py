from cli.modules.hdr import hdr
from cli.modules.build import build_arg
import click

@click.group()
def cli():
    """Manager global"""
    pass

cli.add_command(hdr)
cli.add_command(build_arg)