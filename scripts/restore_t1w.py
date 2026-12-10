"""Copy a TemplateFlow NMT31Sym T1w with the voxel values of its NMT v2.0 file from AFNI.

The T1w images of tpl-NMT31Sym held round(1e4 x / P99.9(x)) of AFNI's values x (an intake
step of 2021, with different factors for the head and the brain images). AFNI distributes
them as int16 integers without scaling, 1 to 1025 (head) and 0 to 1024 (skull-stripped), in
NMT_v2.0_sym.tgz (directory version 21): NMT_v2.0_sym_fh/NMT_v2.0_sym_fh{,_SS}.nii.gz for
res-1 and NMT_v2.0_sym_05mm/NMT_v2.0_sym_05mm{,_SS}.nii.gz for res-2.

This script keeps the TemplateFlow file's header and AFNI extension (the extension's
statistics, 1 to 1025, describe AFNI's values again) and writes AFNI's voxel bytes, with
scl_slope 1 and scl_inter 0 and the sform and qform codes 5 (template). It stops unless both
files have the same grid, type and size.

Usage: python restore_t1w.py AFNI_FILE TEMPLATEFLOW_FILE OUT_FILE
"""

import gzip
import struct
import sys

afni, current, out = sys.argv[1:4]


def read(path):
    with gzip.open(path, 'rb') as f:
        raw = f.read()
    order = next((o for o in '<>' if struct.unpack(f'{o}i', raw[:4])[0] == 348), None)
    if order is None or raw[344:348] != b'n+1\0':
        raise SystemExit(f'{path}: not a single-file NIfTI-1 image')
    return order, raw, int(struct.unpack(f'{order}f', raw[108:112])[0])


order, raw, offset = read(current)
up_order, up_raw, up_offset = read(afni)
if order != up_order:
    raise SystemExit('byte orders differ')
# dim (40-56), datatype and bitpix (70-74), pixdim (76-108), sform rows (280-328)
for start, end in ((40, 56), (70, 74), (76, 108), (280, 328)):
    if raw[start:end] != up_raw[start:end]:
        raise SystemExit(f'header bytes {start}-{end} differ')
up_slope, up_inter = struct.unpack(f'{order}ff', up_raw[112:120])
if (up_slope, up_inter) != (0.0, 0.0) or struct.unpack(f'{order}h', raw[70:72])[0] != 4:
    raise SystemExit('expected int16 without scaling')
data = up_raw[up_offset:]
if len(data) != len(raw) - offset:
    raise SystemExit('voxel data sizes differ')

header = bytearray(raw[:offset])
header[112:120] = struct.pack(f'{order}ff', 1.0, 0.0)
header[252:256] = struct.pack(f'{order}hh', 5, 5)
with open(out, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g:
    g.write(bytes(header) + data)
