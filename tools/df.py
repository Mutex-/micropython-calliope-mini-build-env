# Show the space used and free in the board's file system.
# Run on the board:  micropython/tools/pyboard.py /dev/ttyACM0 tools/df.py
#
# Files are stored in 128-byte chunks holding 126 bytes of data each; a file's
# first chunk also holds its name plus 2 bytes, and a file always takes whole
# chunks. TOTAL is 200 chunks for the current firmware (code ends at ~0x39230;
# the compass calibration page and a spare page sit at the end of flash). If
# the firmware grows, recompute: (0x3F800 - roundup(__etext + data size, 1024)) / 128,
# capped at 240 chunks.
import os
TOTAL = 200 * 126
used = 0
for f in os.listdir():
    s = os.size(f)
    n = (s + 2 + len(f) + 125) // 126
    used += n * 126
    print('%-20s %6d B  %3d chunks' % (f, s, n))
print('used %d of %d B, free %d B' % (used, TOTAL, TOTAL - used))
