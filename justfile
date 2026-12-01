set positional-arguments

# Define the path to the CLI inside the subfolder's venv
app := "gbash/.venv/Scripts/gbash.exe"
emu := "Emulator/target/release/ayydbg.exe"

# Usage: just gbash command blablabla
gbash *args:
    {{app}} "$@"

header-dump *args:
    {{app}} header dump "$@"

header-gen *args:
    {{app}} header gen -b "$1" -o "$2"

build-rom:
    "C:\Program Files\Arm\GNU Toolchain mingw-w64-x86_64-arm-none-eabi\bin\arm-none-eabi-gcc.exe" -mcpu=arm7tdmi -mlittle-endian -nostdlib -T Build/gba.ld -o test.elf Build/bootstrap.S
    "C:\Program Files\Arm\GNU Toolchain mingw-w64-x86_64-arm-none-eabi\bin\arm-none-eabi-objcopy.exe" -O binary test.elf test.bin
    just header-gen test.bin test.gba

comp-tmp:
    "C:\Program Files\Arm\GNU Toolchain mingw-w64-x86_64-arm-none-eabi\bin\arm-none-eabi-gcc.exe" -mcpu=arm7tdmi -c "Games/Test/tmp.c"
    "C:\Program Files\Arm\GNU Toolchain mingw-w64-x86_64-arm-none-eabi\bin\arm-none-eabi-objcopy.exe" -j .text -D tmp.o

build-emu:
    cd Emulator && cargo build --release

run-emu *args:
    {{emu}} --rom "$1" --start

# Set up or update the isolated venv from the root
setup-cli:
    gbash/.venv/Scripts/pip.exe install -e ./gbash