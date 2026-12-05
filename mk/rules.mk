ifeq ($(GAME_DIR),)
$(error provided game directory empty '$(GAME_DIR)'. Set GAME_DIR=/path/to/game ...)
endif

ifeq ($(GAME_DIR), Games/Test)
$(warning GAME_DIR var set to 'Games/Test'. You may have forgot to set it Set GAME_DIR=/path/to/game ...)
endif

ifeq ($(LINKER_SCRIPT),)
$(error no linkerscript file '$(LINKER_SCRIPT)'. Set LINKER_SCRIPT=/path/to/linkerscript.ld ...)
endif

ifeq ($(BOOTSTRAP_S),)
$(error no bootstrap file '$(BOOTSTRAP_S)'. Set BOOTSTRAP_S=/path/to/bootstrap.S ...)
endif

ifeq ($(BUILD_DIR),)
$(error build dir unset '$(BUILD_DIR)'. Set BUILD_DIR=build/ ...)
endif

ifeq ($(GBASH),)
$(error CLI tool unset '$(GBASH)'.)
endif

$(BUILD_DIR)/%.o: %.c
	mkdir -p $(@D)
	"$(CC)" $(CFLAGS) -c $< -o $@

$(BUILD_DIR)/%.o: %.S
	mkdir -p $(@D)
	"$(CC)" $(CFLAGS) -c $< -o $@

$(ELF_OBJ): $(OBJS) $(LINKER_SCRIPT)
	mkdir -p $(@D)
	"$(CC)" $(LDFLAGS) -o $(ELF_OBJ) $(OBJS)

$(BIN_OBJ): $(ELF_OBJ)
	mkdir -p $(@D)
	"$(OBJCOPY)" -O binary $(ELF_OBJ) $(BIN_OBJ)

$(ROM): $(BIN_OBJ)
	mkdir -p $(@D)
	"$(GBASH)" header gen -b $< -o $@

-include $(OBJS:.o=.d)