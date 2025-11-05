connect -url tcp:127.0.0.1:3121

# puts "Cable targets:\n [targets ]"

# Get a list of targets 
set target_list [targets -nocase -filter {jtag_cable_name =~ "Digilent Nexys4DDR 210292747874A" && level==0} -target-properties]

if {[llength $target_list] > 1} {
	puts "Error: Multiple matching targets: $target_list (Make sure only one board is plugged in)"
	exit 1
} elseif {[llength $target_list] == 0} {
    puts "Error: No targets.  Make sure board is plugged in and driver is installed."
    exit 1
}
targets -set -nocase -filter {jtag_cable_name =~ "Digilent Nexys4DDR 210292747874A" && level==0}


fpga -file $::env(BIT_FILE)
targets -set -nocase -filter {name =~ "*microblaze*#0" && bscan=="USER2" }
loadhw -hw $::env(XSA_FILE) -regs
configparams mdm-detect-bscan-mask 2
targets -set -nocase -filter {name =~ "*microblaze*#0" && bscan=="USER2" }
rst -system
after 3000
targets -set -nocase -filter {name =~ "*microblaze*#0" && bscan=="USER2" }
dow $::env(ELF_FILE)
targets -set -nocase -filter {name =~ "*microblaze*#0" && bscan=="USER2" }
con
puts "Programmed and running ELF: $::env(ELF_FILE)"