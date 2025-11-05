import argparse
import os
import pathlib
import re
import subprocess
import sys

import serial

SERIAL = False

XSCT_BIN = pathlib.Path("/tools/Xilinx/Vitis/2024.2/bin/xsct")
SW_PATH = pathlib.Path(__file__).parent.resolve()
RUN_ELF_TCL_PATH = SW_PATH / "run_elf.tcl"

BOARD_PATH = SW_PATH / "board"


class TermColors:
    """Terminal codes for printing in color"""

    PURPLE = "\033[95m"
    BLUE = "\033[94m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    END = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"


def print_color(color, *msg):
    """Print a message in color"""
    print(color + " ".join(str(item) for item in msg), TermColors.END)


def error(*msg, returncode=-1):
    """Print an error message and exit program"""
    print_color(TermColors.RED, "ERROR:", *msg)
    sys.exit(returncode)


def find_serial(interface_id):
    """This function finds device files in /dev that are named ttyUSB* and are using interface 1.
    If 0 or multiple files are found, this function throws an error.
    """
    matches = []
    for dev_path in pathlib.Path("/dev").glob("ttyUSB*"):
        # print(str(dev_path))

        p = subprocess.run(
            ["udevadm", "info", "-q", "path", "-n", dev_path], stdout=subprocess.PIPE
        )

        m = re.search(r"\." + str(interface_id) + r"/ttyUSB", p.stdout.decode())
        if not m:
            continue
        matches.append(dev_path)

    if not matches:
        error(
            "No board could be found.  Make sure the board is plugged in and powered on.  You can also try powering it off and back on."
        )
    if len(matches) > 1:
        error(
            "Multiple boards connected ("
            + ",".join([str(p) for p in matches])
            + "). Make sure only the Nexy4ddr board is plugged in."
        )
    return matches[0]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("elf", help="The elf file to run (ex. 'lab1/lab1.elf')")
    parser.add_argument("bit", help="The top level bit file to run")
    parser.add_argument("xsa", help="The hardware XSA file to use")
    args = parser.parse_args()

    elf_path = pathlib.Path(args.elf).absolute()
    bit_path = args.bit
    xsa_path = args.xsa

    if not elf_path.is_file():
        error("File", elf_path, "does not exist")

    # Find the serial device file
    serial_path = None
    if SERIAL:
        serial_path = find_serial(interface_id=1)

    # Open serial device in nonblocking mode
    if serial_path and SERIAL:
        print_color(
            TermColors.PURPLE, "Capturing output from serial device", serial_path
        )
        try:
            ser = serial.Serial(str(serial_path), baudrate=115200, timeout=0)
        except serial.serialutil.SerialException as exc:
            print(exc)
            error(
                "Could not open serial port. Power the board off and on and then try again."
            )

    print_color(TermColors.PURPLE, "\nProgramming elf file:", elf_path)

    # Execute programming and print output

    # Use xilinx programmer
    my_env = os.environ.copy()
    my_env["BIT_FILE"] = bit_path
    my_env["XSA_FILE"] = xsa_path
    my_env["ELF_FILE"] = elf_path
    cmd = [XSCT_BIN, str(RUN_ELF_TCL_PATH)]
    subprocess.run(cmd, env=my_env)

    if serial_path and SERIAL:
        print_color(
            TermColors.PURPLE + "\nPrinting program output from serial (Ctrl+C to quit)"
        )
        while True:
            try:
                line = ser.readline().decode("ascii", errors="replace")
                if line != "":
                    sys.stdout.write(line)
            except KeyboardInterrupt:
                print("")
                # proc.kill()
                # if args.fileName:
                #     f.close()
                break


if __name__ == "__main__":
    main()
