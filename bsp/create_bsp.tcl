set BSP_PROJ    "standalone_bsp"

platform create -name $BSP_PROJ -hw $::env(XSA_PATH) -out .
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

bsp config stdout axi_uartlite_0
bsp config stdin  axi_uartlite_0

platform generate
platform write
