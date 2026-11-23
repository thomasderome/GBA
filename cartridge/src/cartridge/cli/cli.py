from cli.modules.hdr import hdr
import click

@click.group()
def cli():
    """Manager global"""
    pass

cli.add_command(hdr)