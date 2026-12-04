import click, subprocess

@click.command(name="emu")
@click.option("--rom", "-r", required=True, type=click.Path(exists=True))
@click.option("--start", "-s", is_flag=True, default=False)
@click.option("--fullscreen", "-f", is_flag=False, default=False)
def emu(rom: str, start: bool, fullscreen: bool):
    command = ["ayydbg"]
    if start: command.append("--start")
    if fullscreen: command.append("--fullscreen")
    command.append("--rom")
    command.append(rom)
    subprocess.run(command)