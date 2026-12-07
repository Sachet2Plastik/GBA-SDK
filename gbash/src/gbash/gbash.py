import click

from gbash.header.header import header
from gbash.build.build import build
@click.group()
def gbash():
    pass

gbash.add_command(header)
gbash.add_command(build)

if __name__ == '__main__':
    gbash()