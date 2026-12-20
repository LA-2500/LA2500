#!/usr/bin/env python3
"""Builds the LA2500 patcher page: factory MPC2500 OS 1.24 -> MPC2500.BIN (LA2500) + LA.BIN.

usage: build_patcher.py FACTORY.BIN NEW_MPC2500.BIN NEW_LA.BIN OUT.html

Each output file is encoded as operations against the factory file:
  copy (offset, length)   bytes taken from the user's own factory file
  data (length, bytes)    LA2500 data
Any run of MIN bytes or more that also exists in the factory file is a copy, so the page carries
no such run of factory code. The page checks SHA-256-verified CRC-32 values of input and outputs.
"""
import base64, hashlib, json, os, sys, zlib

MIN = 8
VERSION = '2.2'
FACTORY_SHA256 = '6a09b1801f4c38c2f710028126b70290e907980aea35b18c6e66459004d089b5'
HERE = os.path.dirname(os.path.abspath(__file__))


def varint(n):
    o = bytearray()
    while n > 127:
        o.append(n & 127 | 128); n >>= 7
    o.append(n)
    return bytes(o)


def encode(base, new, index):
    """ops: varint(len << 1 | copy), copy: varint(offset), data: the bytes."""
    out, lit, i, n, copied = bytearray(), bytearray(), 0, len(new), 0

    def flush():
        if lit:
            out.extend(varint(len(lit) << 1)); out.extend(lit); lit.clear()
    while i < n:
        best, at = 0, 0
        if i < len(base) and new[i:i + MIN] == base[i:i + MIN] and n - i >= MIN:
            cand = [i]
        else:
            cand = []
        cand += index.get(new[i:i + MIN], ()) if n - i >= MIN else ()
        for c in cand:
            k, step = MIN, 4096
            while step:                                  # longest match, by blocks
                while k + step <= n - i and new[i + k:i + k + step] == base[c + k:c + k + step]:
                    k += step
                step //= 8
            if k > best:
                best, at = k, c
        if best:
            flush()
            out.extend(varint(best << 1 | 1)); out.extend(varint(at))
            i += best; copied += best
        else:
            lit.append(new[i]); i += 1
    flush()
    return bytes(out), copied


def decode(base, ops):
    out, p = bytearray(), 0

    def rd():
        nonlocal p
        v = s = 0
        while True:
            b = ops[p]; p += 1
            v |= (b & 127) << s; s += 7
            if b < 128:
                return v
    while p < len(ops):
        h = rd()
        if h & 1:
            a = rd(); out += base[a:a + (h >> 1)]
        else:
            out += ops[p:p + (h >> 1)]; p += h >> 1
    return bytes(out)


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    base, core, addon = (open(p, 'rb').read() for p in sys.argv[1:4])
    assert hashlib.sha256(base).hexdigest() == FACTORY_SHA256, 'not the factory OS 1.24 file'
    assert core[:0x10000] == base[:0x10000], 'the boot block must be the factory one'
    assert len(core) <= 0xE0000 + 0x10000, 'longer than the OS area'
    index = {}
    for i in range(len(base) - MIN + 1):
        index.setdefault(base[i:i + MIN], [])
        if len(index[base[i:i + MIN]]) < 24:
            index[base[i:i + MIN]].append(i)
    files = []
    for name, new in (('MPC2500.BIN', core), ('LA.BIN', addon)):
        ops, copied = encode(base, new, index)
        assert decode(base, ops) == new
        z = zlib.compress(ops, 9)
        files.append({'name': name, 'size': len(new), 'crc32': zlib.crc32(new), 'sha256': hashlib.sha256(new).hexdigest(),
                      'opsSize': len(ops), 'ops': base64.b64encode(z).decode()})
        print('%s: %d bytes, %d copied from the factory file, %d new, %d in the page' % (name, len(new), copied, len(new) - copied, len(z)))
    patch = {'version': VERSION, 'base': {'size': len(base), 'crc32': zlib.crc32(base), 'sha256': FACTORY_SHA256}, 'files': files}
    page = open(os.path.join(HERE, 'patcher.template.html'), encoding='utf-8').read()
    html = page.replace('@@VERSION@@', VERSION).replace('@@PATCH@@', json.dumps(patch))
    open(sys.argv[4], 'w', encoding='utf-8', newline='\n').write(html)
    print('wrote %s (%d KB)' % (sys.argv[4], len(html) // 1024))


if __name__ == '__main__':
    main()
