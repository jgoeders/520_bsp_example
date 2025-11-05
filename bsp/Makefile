SHELL := /bin/bash
SOURCE_XILINX_TOOLS = source /tools/Xilinx/Vitis/2024.2/settings64.sh

.PHONY: bsp copy_bsp clean test_app

# === CONFIGURATION ===
export XSA_PATH     = ../demo_1_wrapper.xsa

# === BSP generation ===
bsp:
	$(SOURCE_XILINX_TOOLS) && xsct -eval "source create_bsp.tcl"

clean:
	rm -rf standalone_bsp *.mmi

test_app:
	$(SOURCE_XILINX_TOOLS) && xsct generate_test_app.tcl
