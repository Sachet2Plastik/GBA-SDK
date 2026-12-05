set positional-arguments

# Define the path to the CLI inside the subfolder's venv
app := "gbash/.venv/Scripts/gbash.exe"
emu := "Emulator/target/release/ayydbg.exe"

# Usage: just gbash command blablabla
gbash *args:
    {{app}} "$@"

dump *args:
    {{app}} header dump "$@"

build-emu:
    cd Emulator && cargo build --release

run-emu *args:
    {{emu}} --rom "$1" --start

# Set up or update the isolated venv from the root
setup-cli:
    gbash/.venv/Scripts/pip.exe install -e ./gbash