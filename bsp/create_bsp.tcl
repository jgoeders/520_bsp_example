# APU (A53) BSP
set script_dir [file normalize [file dirname [info script]]]
set board_dir  [file normalize [file join $script_dir ..]]

set BSP_PROJ    "standalone_bsp"

platform create -name $BSP_PROJ -hw $::env(XSA_PATH) -out $script_dir
platform write
platform active $BSP_PROJ

domain create \
  -name        standalone_domain \
  -display-name standalone_domain \
  -os          standalone \
  -proc        microblaze_0 \
  -arch        32-bit \
  -runtime     cpp

domain active standalone_domain

# puts [bsp getlibs]
# puts [bsp listparams -proc]

# bsp config stdout "psu_coresight_0"
# bsp config stdin  "psu_coresight_0"

puts "==== APU: platform generate ===="
platform generate
platform write
