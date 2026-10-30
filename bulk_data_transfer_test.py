import os
import struct

BASE = 0x00000000  # the adder's base address as seen by M_AXI

h2c = os.open("/dev/xdma0_h2c_0", os.O_WRONLY)
c2h = os.open("/dev/xdma0_c2h_0", os.O_RDONLY)

# Host -> FPGA: both operands in one 8-byte transfer (registers 0x00 and 0x04)
os.pwrite(h2c, struct.pack("<II", 1, 2), BASE + 0x00)

# FPGA -> host: read the sum (register 0x08)
data = os.pread(c2h, 4, BASE + 0x08)
print("Sum =", struct.unpack("<I", data)[0])

os.close(h2c)
os.close(c2h)
