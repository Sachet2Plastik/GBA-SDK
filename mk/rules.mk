ifeq ($(GAME_DIR), Games/Test)
$(warning GAME_DIR var set to 'Games/Test'. You may have forgot to set it Set GAME_DIR=/path/to/game ...)
endif

ifeq ($(ROM_NAME),)
$(error provided rom game empty '$(ROM_NAME)'. Check for 'ROM_NAME' in your 'game.mk' file)
endif

ifeq ($(GAME_SOURCES),)
$(error provided game sources empty '$(GAME_SOURCES)'. Check for 'GAME_SOURCES' in your 'game.mk' file)
endif

ifeq ("$(wildcard $(LINKER_SCRIPT))", "")
$(error provided LINKER_SCRIPT file '$(LINKER_SCRIPT)' do not exist.)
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
	"$(GBASH)" header gen -b $< -o $@ --auto-gen

-include $(OBJS:.o=.d)