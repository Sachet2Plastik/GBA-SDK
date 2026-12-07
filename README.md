# GBA-SDK
I don't have a GBA so here an environment to make gba games

A small SDK for building Game Boy Advance ROMs from scratch. It bundles a cross-compilation build system, a CLI (`gbash`) to
inspect and generate cartridge headers, and a debugging emulator.

## Requirements

| Tool | Purpose |
|---|---|
| `arm-none-eabi-*` tools | ARM cross-compiler |
| GNU Make | build system |
| Python 3.9+ | `gbash` CLI |
| `just` (optional) | shortcuts |
| Rust / cargo | to build the emulator (need a gba bios)|
| A GBA BIOS dump (`bios/gba_bios.bin`) | needed by the emulator, **not included** follow [README](Emulator/README.md) for setup|

## Setup

```bash
git clone --recurse-submodules git@github.com:Sachet2Plastik/GBA-SDK.git
cd GBA-SDK
python -m venv gbash/.venv
gbash/.venv/Scripts/pip install -e ./gbash
source ./denv.sh
```

If the submodule is missing: `git submodule update --init`.

## Building a ROM

```bash
make                                    # builds Games/Test -> build/test.gba
make GAME=Name                          # builds Games/Name
make TOOLCHAIN_BIN="C:/path/to/arm/bin" # if arm-none-eabi-gcc is not on PATH
make clean
```

The toolchain is looked up on `PATH`, or in `TOOLCHAIN_BIN` if you set it.
Generated files all go to `build/` by defaut but you can set it with `BUILD_DIR`.

## Using `gbash`

```bash
gbash header dump <rom.gba>                       # print a cartridge header
gbash header gen -b <code.bin> -o <out.gba>       # wrap a binary in a valid header
```

## Project layout

```
Games/<name>/   game.mk + the ROM's own sources
sdk/            code shared by every game (entry/ bootstrap and linker script)
mk/             build logic: toolchain.mk, config.mk, rules.mk
gbash/          Python CLI
Emulator/       emulator (git submodule)
build/          generated files (ignored)
```

## Adding a game

1. Create `Games/<Name>/game.mk` setting `ROM_NAME`, `GAME_SOURCES` and
   optionally `GAME_INCLUDES`.
2. Run `make GAME=<Name>`.

## How the build works

sources -> `.o` -> `.elf` (linked with `sdk/entry/gba.ld`) -> `.bin` (`objcopy`)
-> `.gba` (`gbash header gen`). `make` only rebuilds what changed, including
when a header changes.

## Status

i'm cooked
![samourai_doge.png](assets/samourai_doge.png)