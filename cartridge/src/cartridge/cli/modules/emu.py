import click, subprocess

@click.command(name="emu", help="Launch emu with rom")
@click.option("--rom", "-r", required=True, type=click.Path(exists=True), help="path to rom")
@click.option("--start", "-s", is_flag=True, default=False, help="flag for auto run rom")
@click.option("--fullscreen", "-f", is_flag=False, default=False, help="flag for auto fullscreen emu")
@click.help_option("-h", "--help")
def emu(rom: str, start: bool, fullscreen: bool):
    command = ["ayydbg"]
    if start: command.append("--start")
    if fullscreen: command.append("--fullscreen")
    command.append("--rom")
    command.append(rom)
    subprocess.run(command)