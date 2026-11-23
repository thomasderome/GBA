from hdr.dumper import Card_dumper
import click

@click.group(name="hdr")
def hdr():
    """Manager hdr"""
    pass

@hdr.command(name="dump")
@click.argument("path", type=click.Path(exists=True))
def dumper(path: str):
    rom = Card_dumper(click.format_filename(path))
    click.echo(rom)