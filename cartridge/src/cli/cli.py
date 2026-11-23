import click

@click.group()
def cli():
    """Manager global"""
    pass

@cli.group()
def hdr():
    """Manager hdr"""
    pass

cli()