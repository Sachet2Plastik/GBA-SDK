import json
import sys
from pathlib import Path
import shutil

def find_toolchain():
    return shutil.which("arm-none-eabi-gcc")

def find_gbash():
    return shutil.which(sys.argv[0])

def find_project_root():
    target_name = "mk"
    cwd = Path.cwd()
    for parent in [cwd, *cwd.parents]:
        candidate = parent / target_name
        if candidate.is_dir():
            return parent
    else:
        return None

def find_emu_exe():
    root = find_project_root()
    emulator_release = root / "Emulator" / "target" / "release" / "ayydbg.exe"
    emulator_debug = root / "Emulator" / "target" / "debug" / "ayydbg.exe"
    if emulator_release.is_file():
        return emulator_release
    if emulator_debug.is_file():
        return emulator_debug
    return None