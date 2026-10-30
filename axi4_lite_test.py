import argparse
import os
import struct


def _parse_args() -> argparse.Namespace:
    descr = """
    Script to send two integers to the adder-peripheral using the AXI4-Lite control interface.
    """
    parser = argparse.ArgumentParser(
        description=descr, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("operand_1", type=int, help="First integer to be added.")
    parser.add_argument("operand_2", type=int, help="Second integer to be added.")
    args = parser.parse_args()

    return args


def main():
    args = _parse_args()

    # Open the AXI-Lite user BAR exposed by the XDMA driver
    fd = os.open("/dev/xdma0_user", os.O_RDWR)

    # Write operand A (offset 0x00) and operand B (offset 0x04)
    os.pwrite(fd, struct.pack("<I", args.operand_1), 0x00)
    os.pwrite(fd, struct.pack("<I", args.operand_2), 0x04)

    # Read the sum (offset 0x08)
    data = os.pread(fd, 4, 0x08)
    result = struct.unpack("<I", data)[0]

    print("Sum =", result)

    os.close(fd)


if __name__ == "__main__":
    main()
