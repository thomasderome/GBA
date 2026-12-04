import click, subprocess

@click.command(name="emu")
@click.argument("path", type=click.Path(exists=True))
def emu(path: str):
    subprocess.run(["ayydbg", "--rom", path])