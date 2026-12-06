.PHONY: all clean emu
.DEFAULT_GOAL := all

GAME ?= Test
GAME_DIR ?= Games/$(GAME)
GAME_MK = $(GAME_DIR)/game.mk

ifeq ("$(wildcard $(GAME_DIR)/)","")
$(error provided game folder '$(GAME_DIR)' do not exist. available games dir: $(notdir $(wildcard Games/*)))
endif

ifeq ("$(wildcard $(GAME_MK))","")
$(error missing 'game.mk' file in provided game folder '$(GAME_DIR)'.)
endif


ifneq ($(MAKECMDGOALS),clean)
include $(GAME_DIR)/game.mk
include sdk/sdk.mk
include mk/config.mk
include mk/toolchain.mk
include mk/rules.mk
else
include mk/config.mk
endif

ifeq ($(BUILD_DIR),)
$(error provided '$(BUILD_DIR)' empty. Trying to delete your root are you ?)
endif

all: $(ROM)

clean:
	rm -rf $(BUILD_DIR)/

emu: ;