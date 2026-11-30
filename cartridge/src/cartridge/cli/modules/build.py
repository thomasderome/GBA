import click, subprocess

@click.command(name="build")
def build_arg():
    subprocess.run(["make", "build"])
