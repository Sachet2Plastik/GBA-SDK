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
            print(f"Found: {parent}")
            return parent
    else:
        return None