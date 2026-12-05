TOOLCHAIN_BIN ?=

ifeq ($(TOOLCHAIN_BIN),)
CROSS := arm-none-eabi-
else
CROSS := $(TOOLCHAIN_BIN)/arm-none-eabi-
endif

CC      := $(CROSS)gcc
OBJCOPY := $(CROSS)objcopy
OBJDUMP := $(CROSS)objdump

ifeq ($(shell "$(CC)" --version),)
$(error cannot run '$(CC)'. Set TOOLCHAIN_BIN=/path/to/bin ...)
endif

ifeq ($(shell "$(GBASH)" --help),)
$(error cannot run '$(GBASH)'. source ./denv.sh)
endif