import click
import os
from gbash.header.common import *
@click.command(name="dump", help="dump the header of a .gba file")
@click.argument('rom', type=click.Path(exists=True))
def header_dump(rom):
    click.secho(f"Received ROM file : ", fg='blue', nl=False)
    click.secho(f"{rom}", fg='yellow', bold=True)
    file_stats = os.stat(rom)
    if file_stats.st_size < 192:
        click.secho(f"Rom file too small", fg='red')
        return

    click.secho(f"ROM size : ", fg='blue', nl=False)
    click.secho(f"{file_stats.st_size}\n")
    click.echo("========== DUMPING ==========")
    with open(rom, mode='rb') as file:
        header_content = file.read(192)
        header_extract_entry(header_content)
        header_extract_logo(header_content)
        header_extract_title(header_content)
        header_extract_game_code(header_content)
        header_extract_maker_code(header_content)
        header_extract_fixed_value(header_content)
        header_extract_main_unit_code(header_content)
        header_extract_device_type(header_content)
        header_extract_reserved_area_1(header_content)
        header_extract_software_version(header_content)
        header_complement_check(header_content)
        header_extract_reserved_area_2(header_content)


def header_extract_entry(content):
    raw_entry = content[:ENTRY_END_ADDRESS]
    entry = int.from_bytes(raw_entry, byteorder='little')
    click.secho(f"entry: ", fg='blue', nl=False)
    click.secho(f"0x{entry:08x}")

    if raw_entry[3] != 0xEA:
        click.secho(f"    invalid entry: not an unconditional ARM branch (expected 0xEA)", fg='red')
        return

    offset = entry & 0x00FFFFFF
    if offset & 0x00800000:
        offset -= 0x01000000
    target_addr = 0x08000008 + (offset * 4)

    if target_addr < 0x080000C0:
        click.secho(f"    invalid entry: jumps inside header (0x{target_addr:08x})", fg="red")
        return

    click.secho(f"    valid entry (jumps to 0x{target_addr:08x})\n", fg="green")

def header_extract_logo(content):
    raw_logo = content[ENTRY_END_ADDRESS:LOGO_END_ADDRESS]
    click.secho(f"logo: ", fg='blue', nl=False)
    click.echo(f"{raw_logo.hex()}")

    if raw_logo == NINTENDO_LOGO:
        click.secho("    valid logo\n", fg="green")
        return

    logo_without_debug = bytearray(raw_logo)
    logo_without_debug[152] &= ~0x84
    expected_without_debug = bytearray(NINTENDO_LOGO)
    expected_without_debug[152] &= ~0x84

    if logo_without_debug == expected_without_debug and (raw_logo[152] & 0x84):
        click.secho("Debug mode enabled in logo (offset 0x9C)\n", fg="yellow")
    else:
        click.secho("Nintendo logo mismatch (will fail real hardware BIOS check)\n", fg="red")


def header_extract_title(content):
    raw_title = content[LOGO_END_ADDRESS:GAME_TITLE_END_ADDRESS]
    click.secho(f"title : ", fg='blue', nl=False)
    click.echo(f"{raw_title.decode('ascii', errors='replace').rstrip('\x00')}")

def header_extract_game_code(content):
    raw_game_code = content[GAME_TITLE_END_ADDRESS:GAME_CODE_END_ADDRESS]
    click.secho(f"game code : ", fg='blue', nl=False)

    game_code = raw_game_code.decode('ascii', errors='replace').rstrip('\x00')
    click.echo(f"{game_code} <> ", nl=False)

    U = game_code[0]
    TT = game_code[1:3]
    D = game_code[3:]

    result = resolve_game_code_U(U)
    if result is None:
        click.secho(f"Invalid game code U: got {U}", fg='red')
        return
    click.secho(f"{result} | ", nl=False)

    result = resolve_game_code_D(D)
    if result is None:
        click.secho(f"Unknown game code D: got {D}", fg='yellow')
        return
    click.secho(f"{result}")

def header_extract_maker_code(content):
    raw_maker_code = content[GAME_CODE_END_ADDRESS:MARKER_CODE_END_ADDRESS]
    click.secho(f"maker code : ", fg='blue', nl=False)
    click.echo(f"{raw_maker_code.decode('ascii', errors='replace').rstrip('\x00')}\n")

def header_extract_fixed_value(content):
    raw_value = content[MARKER_CODE_END_ADDRESS:FIXED_VALUE_END_ADDRESS]

    click.secho(f"fixed value : ", fg='blue', nl=False)
    if raw_value == bytes.fromhex("96"):
        click.secho("valid\n", fg='green')
    else:
        click.secho(f"Invalid fixed value: got '0x{raw_value.hex()}', expected '0x96'\n", fg='red')


def header_extract_main_unit_code(content):
    raw_main_unit_code = content[FIXED_VALUE_END_ADDRESS:MAIN_UNIT_CODE_END_ADDRESS]

    click.secho(f"main unit code : ", fg='blue', nl=False)
    if raw_main_unit_code != bytes.fromhex("00"):
        click.secho(f"Invalid unit code: got '{raw_main_unit_code.hex()}', expected '0x00'", fg='red')
    click.secho("valid", fg='green')

def header_extract_device_type(content):
    raw_device_type = content[MAIN_UNIT_CODE_END_ADDRESS:DEVICE_TYPE_END_ADDRESS]

    click.secho(f"device type : ", fg='blue', nl=False)
    click.echo(f"{raw_device_type.hex()}\n")

def header_extract_reserved_area_1(content):
    raw_area = content[DEVICE_TYPE_END_ADDRESS:RESERVED_AREA_1_END_ADDRESS]
    click.secho("reserved area : ", fg='blue', nl=False)
    for bit in raw_area:
        if bit != 0:
            click.secho("Invalid should be zero filled\n", fg='red')
            return
    click.secho("valid\n", fg='green')

def header_extract_software_version(content):
    raw_version = content[RESERVED_AREA_1_END_ADDRESS:SOFTWARE_VERSION_END_ADDRESS]
    click.secho("raw software version : ", fg='blue', nl=False)
    click.secho(f"{raw_version.hex()}")


def header_complement_check(content):
    raw_complement = content[SOFTWARE_VERSION_END_ADDRESS:COMPLEMENT_CHECK_END_ADDRESS]

    click.secho("checksum : ", fg='blue', nl=False)
    own_checksum = header_calculate_checksum(content)
    extracted_checksum = int(raw_complement.hex(), 16)

    if own_checksum != extracted_checksum:
        click.secho(f"Invalid checksum; got {extracted_checksum}, expected {own_checksum}\n", fg='red')
        return

    click.secho("valid\n", fg='green')

def header_extract_reserved_area_2(content):
    raw_area = content[COMPLEMENT_CHECK_END_ADDRESS:RESERVED_AREA_2_END_ADDRESS]
    click.secho("reserved area 2 : ", fg='blue', nl=False)
    for bit in raw_area:
        if bit != 0:
            click.secho("Invalid should be zero filled", fg='red')
            return
    click.secho("valid", fg='green')
