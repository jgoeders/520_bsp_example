cmake_minimum_required(VERSION 3.14.5)

project(my520)

set(VITIS_PATH /tools/Xilinx/Vitis/2024.2)

set(CMAKE_C_COMPILER "${VITIS_PATH}/gnu/microblaze/lin/bin/mb-gcc")
set(CMAKE_CXX_COMPILER "${VITIS_PATH}/gnu/microblaze/lin/bin/mb-g++")

set(XSA_PATH ${CMAKE_CURRENT_SOURCE_DIR}/demo_1_wrapper.xsa)

set(ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
set(BSP_DIR_PATH ${ROOT_PATH}/bsp)

#  [1/2] /tools/Xilinx/Vitis/2024.2/gnu/microblaze/lin/bin/mb-gcc  -isystem /home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/include -isystem /tools/Xilinx/Vitis/2024.2/gnu/microblaze/lin/x86_64-oesdk-linux/usr/lib/microblaze-xilinx-elf/gcc/microblaze-xilinx-elf/13.3.0/include -isystem /tools/Xilinx/Vitis/2024.2/gnu/microblaze/lin/x86_64-oesdk-linux/usr/lib/microblaze-xilinx-elf/gcc/microblaze-xilinx-elf/13.3.0/include-fixed -isystem /tools/Xilinx/Vitis/2024.2/gnu/microblaze/lin/microblazeeb-xilinx-elf/usr/include -O2 -mlittle-endian -mxl-soft-mul -mcpu=v11.0 -DSDT  -MMD -MP -specs=/home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/Xilinx.spec -I/home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/include -Wall -Wextra      -O0  -g3     -U__clang__ "-D__FILENAME__=\"\$(subst /home/jgoeders/temp/vitis_workspace/app_component/src/,,\$(abspath \$<))\"" -MD -MT CMakeFiles/app_component.elf.dir/main.c.obj -MF CMakeFiles/app_component.elf.dir/main.c.obj.d -o CMakeFiles/app_component.elf.dir/main.c.obj -c /home/jgoeders/temp/vitis_workspace/app_component/src/main.c

add_compile_options("-mlittle-endian")
add_compile_options("-mxl-soft-mul")
add_compile_options("-mcpu=v11.0")
add_compile_options("-DSDT")
add_compile_options("-MMD")
add_compile_options("-MP")
add_compile_options("-specs=${BSP_DIR_PATH}/Xilinx.spec")
add_compile_options("-Wall")
add_compile_options("-Wextra")
add_compile_options("-O0")
add_compile_options("-g3")

# add_compile_options("-c")
# add_compile_options("-fmessage-length=0")
# add_compile_options("-Wl,--no-relax")
# add_compile_options("-ffunction-sections")
# add_compile_options("-fdata-sections")

#  [2/2] : && /tools/Xilinx/Vitis/2024.2/gnu/microblaze/lin/bin/mb-gcc -O2 -mlittle-endian -mxl-soft-mul -mcpu=v11.0 -DSDT  -MMD -MP -specs=/home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/Xilinx.spec -I/home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/include -Wall -Wextra      -O0  -g3     -U__clang__  -Wl,--no-relax -Wl,--gc-sections       CMakeFiles/app_component.elf.dir/main.c.obj -o app_component.elf -L/home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/lib -Wl,-T  -Wl,"/home/jgoeders/temp/vitis_workspace/app_component/src/lscript.ld"  -L"/home/jgoeders/temp/vitis_workspace/app_component/src/"  -L"/home/jgoeders/temp/vitis_workspace/platform/export/platform/sw/standalone_microblaze_0/lib/"  -L"/"  -Wl,--start-group,-lxilstandalone  -lxiltimer  -lgloss  -lxil  -lgcc  -lc  -Wl,--end-group && cd /home/jgoeders/temp/vitis_workspace/app_component/build && mb-size --format=berkeley app_component.elf && mb-size --format=berkeley app_component.elf > /home/jgoeders/temp/vitis_workspace/app_component/build/app_component.elf.size

add_link_options("-O0")
add_link_options("-g3")
add_link_options("-mlittle-endian")
add_link_options("-mxl-soft-mul")
add_link_options("-mcpu=v11.0")
add_link_options("-DSDT")
add_link_options("-MMD")
add_link_options("-MP")
add_link_options("-specs=${BSP_DIR_PATH}/Xilinx.spec")
add_link_options("-Wall")
add_link_options("-Wextra")
add_link_options("-Wl,--no-relax")
add_link_options("-Wl,--gc-sections")
add_link_options("-Wl,-T")
add_link_options("-Wl,${CMAKE_CURRENT_LIST_DIR}/bsp/lscript.ld")
add_link_options("")
add_link_options("")
add_link_options("")
add_link_options("")
add_link_options("")
add_link_options("")

link_libraries(gloss)
link_libraries(xil)
link_libraries(gcc)
link_libraries(c)
link_libraries(gloss)
link_libraries(xil)
link_libraries(gcc)
link_libraries(c)

# === Generate BSP ===
add_custom_command(
  OUTPUT ${BSP_DIR_PATH}/standalone_bsp/microblaze_0/standalone_domain/bsp/microblaze_0/lib/libxil.a
  COMMAND XSA_PATH=${XSA_PATH} VITIS_PATH=${VITIS_PATH} make bsp
  DEPENDS ${XSA_PATH}
  WORKING_DIRECTORY ${BSP_DIR_PATH}
  COMMENT "Generating BSP"
)

add_custom_target(bsp DEPENDS ${BSP_DIR_PATH}/standalone_bsp/microblaze_0/standalone_domain/bsp/microblaze_0/lib/libxil.a)

link_directories(${BSP_DIR_PATH}/standalone_bsp/microblaze_0/standalone_domain/bsp/microblaze_0/lib)

include_directories(${BSP_DIR_PATH}/standalone_bsp/microblaze_0/standalone_domain/bsp/microblaze_0/include)

add_subdirectory(src)