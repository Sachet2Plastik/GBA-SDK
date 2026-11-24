ENTRY_SIZE = 4
ENTRY_END_ADDRESS = ENTRY_SIZE

LOGO_SIZE = 156
LOGO_END_ADDRESS = ENTRY_END_ADDRESS + LOGO_SIZE

NINTENDO_LOGO = bytes.fromhex(
    "24ffae51699aa2213d84820a84e409ad11248b98c0817f21a352be199309ce20"
    "10464a4af82731ec58c7e83382e3cebf85f4df94ce4b09c194568ac01372a7fc"
    "9f844d73a3ca9a615897a327fc039876231dc7610304ae56bf38840040a70efd"
    "ff52fe036f9530f197fbc08560d68025a963be03014e38e2f9a234ffbb3e0344"
    "780090cb88113a9465c07c6387f03cafd625e48b380aac7221d4f807"
)

GAME_TITLE_SIZE = 12
GAME_TITLE_END_ADDRESS = LOGO_END_ADDRESS + GAME_TITLE_SIZE

GAME_CODE_SIZE = 4
GAME_CODE_END_ADDRESS = GAME_TITLE_END_ADDRESS + GAME_CODE_SIZE

MARKER_CODE_SIZE = 2
MARKER_CODE_END_ADDRESS = GAME_CODE_END_ADDRESS + MARKER_CODE_SIZE

FIXED_VALUE_SIZE = 1
FIXED_VALUE_END_ADDRESS = MARKER_CODE_END_ADDRESS + FIXED_VALUE_SIZE

MAIN_UNIT_CODE_SIZE = 1
MAIN_UNIT_CODE_END_ADDRESS = FIXED_VALUE_END_ADDRESS + MAIN_UNIT_CODE_SIZE

DEVICE_TYPE_SIZE = 1
DEVICE_TYPE_END_ADDRESS = MAIN_UNIT_CODE_END_ADDRESS + DEVICE_TYPE_SIZE

RESERVED_AREA_1_SIZE = 7
RESERVED_AREA_1_END_ADDRESS = DEVICE_TYPE_END_ADDRESS + RESERVED_AREA_1_SIZE

SOFTWARE_VERSION_SIZE = 1
SOFTWARE_VERSION_END_ADDRESS = RESERVED_AREA_1_END_ADDRESS + SOFTWARE_VERSION_SIZE

COMPLEMENT_CHECK_SIZE = 1
COMPLEMENT_CHECK_END_ADDRESS = SOFTWARE_VERSION_END_ADDRESS + COMPLEMENT_CHECK_SIZE

RESERVED_AREA_2_SIZE = 2
RESERVED_AREA_2_END_ADDRESS = COMPLEMENT_CHECK_END_ADDRESS + RESERVED_AREA_2_SIZE


VALID_GAME_CODE_U = ["A", "B", "C", "F", "K", "P", "R", "U", "V"]
def resolve_game_code_U(code: str):
    match code:
        case "A":
            return "Normal game; Older titles (mainly 2001..2003)"
        case "B":
            return "Normal game; Newer titles (2003..)"
        case "C":
            return "Normal game; Not used yet, but might be used for even newer titles"
        case "F":
            return "Famicom/Classic NES Series (software emulated NES games)"
        case "K":
            return "Yoshi and Koro Koro Puzzle (acceleration sensor)"
        case "P":
            return "e-Reader (dot-code scanner) (or NDS PassMe image when gamecode='PASS')"
        case "R":
            return "Warioware Twisted (cartridge with rumble and z-axis gyro sensor)"
        case "U":
            return "Boktai 1 and 2 (cartridge with RTC and solar sensor)"
        case "V":
            return "Drill Dozer (cartridge with rumble)"
    return None

VALID_GAME_CODE_D = ["J", "P", "F", "S", "E", "D", "I"]
def resolve_game_code_D(code: str):
    match code:
        case "J":
            return "Japan"
        case "P":
            return "Europe/Elsewhere"
        case "F":
            return "French"
        case "S":
            return "Spain"
        case "E":
            return "USA/English"
        case "D":
            return "German"
        case "I":
            return "Italian"
    return None

def header_calculate_checksum(content):
    chk = 0
    for i in range(0xA0, 0xBC + 0x01):
        chk = chk - content[i]

    return (chk-0x19) & 0xFF