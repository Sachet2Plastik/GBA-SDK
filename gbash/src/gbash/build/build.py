import click
import subprocess
from pathlib import Path

from gbash.config.public import find_project_root, find_gbash

@click.command(name="build", help="build a game and give a rom in a .gba file")
@click.option('-T', '--toolchain', envvar='TOOLCHAIN_BIN', type=str)
@click.argument('game')
def build(toolchain, game: str):
    cmd = ["make", f"GAME={game}"]

    gbash = find_gbash()
    if gbash is None:
        click.secho("GBASH not found ? what..", fg='red')
        return
    else:
        cmd.append(f"GBASH={Path(gbash).as_posix()}")

    root = find_project_root()

    if root is None:
        raise click.ClickException("Project root folder not found")

    if toolchain is not None:
        cmd.append(f"TOOLCHAIN_BIN={toolchain}")

    result = subprocess.run(cmd, cwd=root)
    raise SystemExit(result.returncode)