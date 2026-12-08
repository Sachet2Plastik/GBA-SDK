import click

from gbash.header.header import header
from gbash.build.build import build
from gbash.emu.emu import emu
@click.group()
def gbash():
    pass

gbash.add_command(header)
gbash.add_command(build)
gbash.add_command(emu)

if __name__ == '__main__':
    gbash()