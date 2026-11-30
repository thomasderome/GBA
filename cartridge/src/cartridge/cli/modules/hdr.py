from core.hdr.dumper import Card_dumper
from core.hdr.maker import Card_maker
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

def validate_max_length(ctx, param, value):
    if value == None and len(value) > 12:
        raise click.BadParameter("Input cannot exceed 12 characters.")
    return value

@hdr.command(name="gen")
@click.option("-b", "--binary", required=True, type=click.Path(exists=True), help="Input binary")
@click.option("-o", "--output", required=True, type=click.Path(exists=False), help="Output binary")
@click.option("-n", "--name", required=True, help="Name (max 12 chars)")
def make(binary: str, output: str, name: str):
    if name == None or len(name) > 12:
        click.echo("Max size 12 charactere")
        return
    rom = Card_maker(binary, output)
    rom.create(name)