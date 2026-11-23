import click
from ..hdr.dumper import Card_dumper

@hdr.command()
@click.argument("dump")
@click.argument("path", type=click.Path())
def dumper(path: str):
    Card_dumper(click.format_filename(path))