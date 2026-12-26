import os
import sys

indir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'

name = os.listdir(indir)[0]
with open(os.path.join(indir, name), 'rb') as f:
    s = f.read()

# digits -> spaces, everything else -> spaces: split the line into letters and counts
DIGIT_TO_SPACE = bytes.maketrans(b'0123456789', b' ' * 10)
KEEP_DIGITS = bytes(bytearray([c if 48 <= c <= 57 else 32 for c in range(256)]))

letters = s.translate(DIGIT_TO_SPACE).split()
counts = s.translate(KEEP_DIGITS).split()

out = bytearray()
for ch, n in zip(letters, counts):
    out += ch * int(n)
out += b'\n'

case = name[:-3] if name.endswith('.in') else name
with open(os.path.join(outdir, case + '.out'), 'wb') as f:
    f.write(out)
