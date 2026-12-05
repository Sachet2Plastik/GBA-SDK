.PHONY: all clean show emu odump
.DEFAULT_GOAL := all

GAME ?= Test
GAME_DIR ?= Games/$(GAME)

include $(GAME_DIR)/game.mk
include sdk/sdk.mk
include mk/config.mk
include mk/toolchain.mk
include mk/rules.mk

all: $(ROM)

odump:
	"$(CC)" -mcpu=arm7tdmi -c $(SOURCES)
	"$(OBJDUMP)" -j .text -D $(addsuffix .o, $(SOURCES))

clean:
	rm -rf build/

emu: ;

show:
	$(info set toolchain to $(TOOLCHAIN_BIN))