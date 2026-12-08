import click
import subprocess
from pathlib import Path

from gbash.utils.utils import find_project_root, find_gbash

@click.command(name="build", help="build a game and give a rom in a .gba file")
@click.option('-T', '--toolchain', envvar='TOOLCHAIN_BIN', type=str)
@click.argument('game', metavar='<GAME_FOLDER>')
def build(toolchain, game: str):
    cmd_make = ["make", f"GAME={game}"]

    gbash = find_gbash()
    if gbash is None:
        click.secho("GBASH not found ? what..", fg='red')
        return
    else:
        cmd_make.append(f"GBASH={Path(gbash).as_posix()}")

    root = find_project_root()

    if root is None:
        raise click.ClickException("Project root folder not found")

    if toolchain is not None:
        cmd_make.append(f"TOOLCHAIN_BIN={toolchain}")

    result = subprocess.run(cmd_make, cwd=root)
    raise SystemExit(result.returncode)