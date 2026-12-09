BUILD_DIR ?= build
ROMs_DIR ?= ROMs/built
GBASH ?= gbash

ifneq ($(MAKECMDGOALS),clean)
ifeq ($(shell "$(GBASH)" --help),)
$(error cannot run '$(GBASH)'. source ./denv.sh)
endif
endif

ROM := $(ROMs_DIR)/$(ROM_NAME).gba

SOURCES += $(GAME_SOURCES) $(SDK_SOURCES)
INCLUDES += $(GAME_INCLUDES) $(SDK_INCLUDES)

LINKER_SCRIPT ?= sdk/entry/gba.ld
BOOTSTRAP_S ?= sdk/entry/bootstrap.S

CFLAGS = -Wall -Wextra -MMD -MP -mcpu=arm7tdmi -mlittle-endian $(addprefix -I, $(INCLUDES))
LDFLAGS = -nostdlib -T $(LINKER_SCRIPT)


OBJS = $(addprefix $(BUILD_DIR)/,$(addsuffix .o,$(basename $(SOURCES))))
ELF_OBJ ?= $(BUILD_DIR)/$(ROM_NAME).elf
BIN_OBJ ?= $(BUILD_DIR)/$(ROM_NAME).bin

