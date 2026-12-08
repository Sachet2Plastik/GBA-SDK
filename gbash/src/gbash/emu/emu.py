import click
import subprocess

from gbash.utils.utils import find_project_root, find_emu_exe

@click.command(name="emu", help="run or build the emulator")
@click.option('--rom', type=click.Path(exists=True), help="[required except if building]")
@click.option('-F', '--fullscreen', is_flag=True, help="Run the emulator in fullscreen" )
@click.option('-S', '--start', is_flag=True, help="Start directly the emulation")
@click.option('--build', type=click.Choice(['dev', 'release'], case_sensitive=False), help='Build the emulator')
def emu(rom, fullscreen, start, build):
    root = find_project_root()
    emulator = find_emu_exe()
    emu_dir = root / "Emulator"
    if build is not None:
        if build == "dev":
            result = subprocess.run(["cargo", "build", "--profile", "dev"], cwd=emu_dir)
            raise SystemExit(result.returncode)
        elif build == "release":
            result = subprocess.run(["cargo", "build", "--release"], cwd=emu_dir)
            raise SystemExit(result.returncode)

    if rom is None:
        raise click.UsageError("Rom required")

    if emulator is None:
        result = subprocess.run(["cargo", "build", "--profile", "dev"], cwd=emu_dir)
        emulator = find_emu_exe()
        if emulator is None:
            click.secho("emulator build failed", fg='red')
            raise SystemExit(result.returncode)

    cmd = [emulator, "--rom", rom]
    if fullscreen:
        cmd.append("--fullscreen")
    if start:
        cmd.append("--start")

    result = subprocess.run(cmd)
    raise SystemExit(result.returncode)