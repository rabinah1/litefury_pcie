import argparse
import os
import struct


def _parse_args() -> argparse.Namespace:
    descr = """
    Script to send two integers to the adder-peripheral using bulk transfer.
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

    h2c = os.open("/dev/xdma0_h2c_0", os.O_WRONLY)
    c2h = os.open("/dev/xdma0_c2h_0", os.O_RDONLY)

    # Host -> FPGA: both operands in one 8-byte transfer (registers 0x00 and 0x04)
    os.pwrite(h2c, struct.pack("<II", args.operand_1, args.operand_2), 0x00)

    # FPGA -> host: read the sum (register 0x08)
    data = os.pread(c2h, 4, 0x08)
    print("Sum =", struct.unpack("<I", data)[0])

    os.close(h2c)
    os.close(c2h)


if __name__ == "__main__":
    main()
