import click
from gbash.header.header import header
@click.group()
def gbash():
    pass

gbash.add_command(header)

if __name__ == '__main__':
    gbash()