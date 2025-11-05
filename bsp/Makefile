SHELL := /bin/bash
SOURCE_XILINX_TOOLS = source $(VITIS_PATH)/settings64.sh

.PHONY: bsp clean

# === BSP generation ===
bsp:
	$(SOURCE_XILINX_TOOLS) && xsct -eval "source create_bsp.tcl"

clean:
	rm -rf standalone_bsp *.mmi
