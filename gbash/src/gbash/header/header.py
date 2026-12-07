import click

from gbash.header.dump import header_dump
from gbash.header.generate import header_generate
@click.group(help='header related commands')
def header():
    pass

header.add_command(header_dump)
header.add_command(header_generate)