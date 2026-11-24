set positional-arguments

# Define the path to the CLI inside the subfolder's venv
app := "gbash/.venv/Scripts/gbash.exe"

# Usage: just gbash command blablabla
gbash *args:
    {{app}} "$@"

header-dump *args:
    {{app}} header dump "$@"

# Set up or update the isolated venv from the root
setup-cli:
    gbash/.venv/Scripts/pip.exe install -e ./gbash