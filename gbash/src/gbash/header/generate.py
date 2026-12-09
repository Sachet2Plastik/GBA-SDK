import click
import os

from gbash.header.common import *

@click.command(name="gen", help="generate the header of a .gba file")
@click.option('-b', '--binary', type=click.Path(exists=True, readable=True, dir_okay=False), help='input binary file [required]')
@click.option('-o', '--output', type=click.Path(exists=False, writable=True, dir_okay=False), help='output filename [required]')
@click.option('-A', '--auto-gen', is_flag=True, help="Used to prefill metadata with default value", default=False)
def header_generate(binary, output, auto_gen):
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

    header : bytearray = bytearray([0x00] * 192)

    with open(binary, 'rb') as b:
        binary = b.read()
        
        generate_entry(header)
        generate_logo(header)
        generate_game_title(header, auto_gen)
        generate_game_code(header, auto_gen)
        generate_maker_code(header, auto_gen)
        generate_fixed_value(header)
        generate_main_unit_code(header)
        generate_device_type(header)
        generate_reserved_area_1(header)
        generate_software_version(header)
        generate_checksum(header)
        generate_reserved_area_2(header)
        with open(output, 'wb+') as o:
            o.seek(0, 0)
            o.write(header)
            o.write(binary)
    
    
def generate_entry(header):
    offset = (RESERVED_AREA_2_END_ADDRESS - 8) // 4
    instruction = 0xEA000000 | (offset & 0x00FFFFFF)
    header[:ENTRY_END_ADDRESS] = instruction.to_bytes(4, byteorder="little")
    
def generate_logo(header):
    header[ENTRY_END_ADDRESS:LOGO_END_ADDRESS] = NINTENDO_LOGO

def generate_game_title(header, auto_gen):
    if not auto_gen:
        input_title = click.prompt('Please enter game title (Max 12 chars)', type=str)
    else:
        input_title = "AUTOGEN"
    padded_title = input_title.upper().encode()[:12].ljust(12, b'\x00')
    
    header[LOGO_END_ADDRESS:GAME_TITLE_END_ADDRESS] = padded_title

def generate_game_code(header, auto_gen):
    if not auto_gen:
        input_game_code_U = click.prompt('Please enter game code U (1 char)', default="C", type=str).upper()[:1]
        click.echo(f"\tread as: '{input_game_code_U}'")
    else:
        input_game_code_U = "C"
    result = resolve_game_code_U(input_game_code_U)
    if result is None:
        click.secho("Unknown game code U; ", fg='red', nl=False)
        click.secho(f"Valid U codes : {VALID_GAME_CODE_U}", fg='yellow')

    if not auto_gen:
        input_game_code_TT = click.prompt('Please enter game code TT (2 chars): ', type=str).upper()[:2]
        click.echo(f"\tread as: '{input_game_code_TT}'")
    else:
        input_game_code_TT = "AG"

    if not auto_gen:
        input_game_code_D = click.prompt('Please enter game code D (1 char)', default="E", type=str).upper()[:1]
        click.echo(f"\tread as: '{input_game_code_D}'")
    else:
        input_game_code_D = "E"
    result = resolve_game_code_D(input_game_code_D)
    if result is None:
        click.secho("Unknown game code D; ", fg='red', nl=False)
        click.secho(f"Valid localization : {VALID_GAME_CODE_D}", fg='yellow')
    
    result = (input_game_code_U + input_game_code_TT + input_game_code_D).encode()
    header[GAME_TITLE_END_ADDRESS:GAME_CODE_END_ADDRESS] = result

def generate_maker_code(header, auto_gen):
    if not auto_gen:
        input_maker_code = click.prompt('Please enter maker code (2 chars)', type=str).upper()[:2].encode()
    else:
        input_maker_code = "00".encode()
    header[GAME_CODE_END_ADDRESS:MARKER_CODE_END_ADDRESS] = input_maker_code

def generate_fixed_value(header):
    header[MARKER_CODE_END_ADDRESS:FIXED_VALUE_END_ADDRESS] = bytes.fromhex("96")

def generate_main_unit_code(header):
    header[FIXED_VALUE_END_ADDRESS:MAIN_UNIT_CODE_END_ADDRESS] = bytes.fromhex("00")

def generate_device_type(header):
    header[MAIN_UNIT_CODE_END_ADDRESS:DEVICE_TYPE_END_ADDRESS] = bytes.fromhex("00")

def generate_reserved_area_1(header):
    header[DEVICE_TYPE_END_ADDRESS:RESERVED_AREA_1_END_ADDRESS] = bytes.fromhex("00000000000000")

def generate_software_version(header):
    header[RESERVED_AREA_1_END_ADDRESS:SOFTWARE_VERSION_END_ADDRESS] = bytes.fromhex("00")

def generate_checksum(header):
    header[SOFTWARE_VERSION_END_ADDRESS:COMPLEMENT_CHECK_END_ADDRESS] = bytes([header_calculate_checksum(header)])

def generate_reserved_area_2(header):
    header[COMPLEMENT_CHECK_END_ADDRESS:RESERVED_AREA_2_END_ADDRESS] = bytes.fromhex("0000")