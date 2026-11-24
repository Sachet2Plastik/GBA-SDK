import click
import os

from gbash.header.common import *

@click.command(name="gen", help="generate the header of a .gba file")
@click.option('-b', '--binary', type=click.Path(exists=True, readable=True, dir_okay=False), help='input binary file [required]')
@click.option('-o', '--output', type=click.Path(exists=False, writable=True, dir_okay=False), help='output filename [required]')
@click.option('-n', '--name', default="filename", help='internal cartridge name (default: filename)')
def header_generate(binary, output, name):
    if binary is None:
        click.secho("[output] option required", fg='red')
        return

    if output is None:
        click.secho("[output] option required", fg='red')
        return

    click.secho("received input : ", fg='blue', nl=False)
    click.echo(f"{binary}")
    click.secho("received output : ", fg='blue', nl=False)
    click.echo(f"{output}")
    click.secho("received name : ", fg='blue', nl=False)
    click.echo(f"{name}")

    header : bytearray = bytearray([0x00] * 192)

    with open(output, 'r+') as f:
        content = f.read()
        f.seek(0, 0)
        f.write(header)
