cmake_minimum_required(VERSION 3.14.5)

project(my520)

# set(CMAKE_BUILD_TYPE Debug)

set(CMAKE_C_COMPILER "$ENV{VITIS_PATH}/gnu/microblaze/lin/bin/mb-gcc")
set(CMAKE_CXX_COMPILER "$ENV{VITIS_PATH}/gnu/microblaze/lin/bin/mb-g++")

set(ROOT_PATH ${CMAKE_CURRENT_SOURCE_DIR})
set(BSP_DIR_PATH ${ROOT_PATH}/bsp)

# mb-gcc -Wall -O0 -g3 -c -fmessage-length=0 -MT"src/helloworld.o" -IC:/Users/squallzz/workspaces/vitis_2020.2/encrypted_ip/export/encrypted_ip/sw/encrypted_ip/standalone_microblaze_0/bspinclude/include -mlittle-endian -mcpu=v11.0 -mxl-soft-mul -Wl,--no-relax -ffunction-sections -fdata-sections -MMD -MP -MF"src/helloworld.d" -MT"src/helloworld.o" -o "src/helloworld.o" "../src/helloworld.c"
# New compiler command
# mb-g++ -Wall -O0 -g3 -c -fmessage-length=0 -MT"main.o" -I/home/danh444/generatingNewDotAFile/NEWDOTAFILE/export/NEWDOTAFILE/sw/NEWDOTAFILE/standalone_domain/bspinclude/include -mlittle-endian -mcpu=v11.0 -mxl-soft-mul -Wl,--no-relax -ffunction-sections -fdata-sections -MMD -MP -MF"main.d" -MT"main.o" -o "main.o" "../main.cpp"
# What Goeders is doing
# /tools/Xilinx/Vitis/2020.2/gnu/microblaze/lin/bin/mb-g++  -I/home/danh444/RealResearch/encrypted_ip/sw/board/bsp/include -Wall -O0 -g3 -c -fmessage-length=0 -mlittle-endian -mcpu=v11.0 -mxl-soft-mul -Wl,--no-relax -ffunction-sections -fdata-sections -MMD -MP -MD -MT src/CMakeFiles/helloworld.elf.dir/main.cpp.o -MF CMakeFiles/helloworld.elf.dir/main.cpp.o.d -o CMakeFiles/helloworld.elf.dir/main.cpp.o -c /home/danh444/RealResearch/encrypted_ip/sw/src/main.cppadd_compile_options("-Wall")
add_compile_options("-O0")
add_compile_options("-g3")
add_compile_options("-c")
add_compile_options("-fmessage-length=0")
add_compile_options("-mlittle-endian")
add_compile_options("-mcpu=v11.0")
add_compile_options("-mxl-soft-mul")
add_compile_options("-Wl,--no-relax")
add_compile_options("-ffunction-sections")
add_compile_options("-fdata-sections")
add_compile_options("-MMD")
add_compile_options("-MP")

# mb-gcc -Wl,-T -Wl,../src/lscript.ld -LC:/Users/squallzz/workspaces/vitis_2020.2/encrypted_ip/export/encrypted_ip/sw/encrypted_ip/standalone_microblaze_0/bsplib/lib -mlittle-endian -mcpu=v11.0 -mxl-soft-mul -Wl,--no-relax -Wl,--gc-sections -o "helloworld.elf"  ./src/helloworld.o ./src/platform.o   -Wl,--start-group,-lxil,-lgcc,-lc,--end-group
add_link_options("-Wl,-T")
add_link_options("-Wl,${CMAKE_CURRENT_LIST_DIR}/board/lscript.ld")
add_link_options("-mlittle-endian")
add_link_options("-mcpu=v11.0")
add_link_options("-mxl-soft-mul")
add_link_options("-Wl,--no-relax")
add_link_options("-Wl,--gc-sections")
add_link_options("")
add_link_options("")
add_link_options("")
add_link_options("")
add_link_options("")
add_link_options("")

# === Generate BSP ===
add_custom_command(
  OUTPUT ${SELECTED_BOARD_DIR}/bsp/standalone_${CORE}/export/standalone_${CORE}/sw/standalone_${CORE}/boot/fsbl.elf
  COMMAND ${CMAKE_COMMAND} -E env CORE=${CORE} make bsp
  WORKING_DIRECTORY ${CMAKE_CURRENT_SOURCE_DIR}
  COMMENT "Generating BSP if needed"
)

add_custom_target(bsp DEPENDS ${SELECTED_BOARD_DIR}/bsp/standalone_${CORE}/export/standalone_${CORE}/sw/standalone_${CORE}/boot/fsbl.elf)


link_directories(board/bsp/lib)

include_directories(board/bsp/include)

add_subdirectory(src)