import click, subprocess

@click.command(name="build", help="Build with makefile")
def build_arg():
    subprocess.run(["make", "build"])
