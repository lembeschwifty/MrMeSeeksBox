#!/usr/bin/env python3
"""Verify mr-meeseeks-box-demo.gif: parse the GIF89a structure and
LZW-decode every frame, comparing pixel-exact against freshly rendered
source frames from generate-gif.py.

Note: a round-trip against this file's own decoder is NOT independent
verification (paired bugs cancel out). For full confidence, also decode
the GIF with a third-party decoder, e.g. omggif:

    curl -fsSL https://raw.githubusercontent.com/deanm/omggif/master/omggif.js -o omggif.js
    node -e "const o=require('./omggif.js'),fs=require('fs'); \\
      const g=new o.GifReader(fs.readFileSync('mr-meeseeks-box-demo.gif')); \\
      const p=new Uint8Array(g.width*g.height*4); \\
      for(let i=0;i<g.numFrames();i++) g.decodeAndBlitFrameRGBA(i,p); \\
      console.log('omggif: '+g.numFrames()+' frames OK');"
"""
import struct, sys, os, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "generate_gif", os.path.join(os.path.dirname(os.path.abspath(__file__)), "generate-gif.py"))
generate_gif = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(generate_gif)
render_frame, W, H, PALETTE = generate_gif.render_frame, generate_gif.W, generate_gif.H, generate_gif.PALETTE


def lzw_decode(data, mcs):
    clear, eoi = 1 << mcs, (1 << mcs) + 1
    code_size = mcs + 1
    bits = []
    for b in data:
        for i in range(8):
            bits.append((b >> i) & 1)
    pos = 0
    def read(width):
        nonlocal pos
        v = 0
        for i in range(width):
            v |= bits[pos + i] << i
        pos += width
        return v
    table = {i: (i,) for i in range(1 << mcs)}
    next_code = eoi + 1
    out = []
    prev = None
    while pos + code_size <= len(bits):
        code = read(code_size)
        if code == clear:
            table = {i: (i,) for i in range(1 << mcs)}
            next_code = eoi + 1
            code_size = mcs + 1
            prev = None
            continue
        if code == eoi:
            break
        if code in table:
            entry = table[code]
        elif prev is not None and code == next_code:
            entry = prev + (prev[0],)
        else:
            raise ValueError(f"bad code {code} (next={next_code})")
        out.extend(entry)
        if prev is not None:
            table[next_code] = prev + (entry[0],)
            next_code += 1
            # decoder lags the encoder by one entry; this encoder widens at
            # (1 << size) + 1, so the decoder widens at exactly (1 << size)
            if next_code == (1 << code_size) and code_size < 12:
                code_size += 1
        prev = entry
    return out


def parse(path):
    d = open(path, "rb").read()
    assert d[:6] == b"GIF89a", "bad header"
    w, h = struct.unpack("<HH", d[6:10])
    assert (w, h) == (W, H), f"size {w}x{h}"
    packed = d[10]
    assert packed & 0x80, "no GCT"
    n = 2 ** ((packed & 7) + 1)
    assert n == 16, f"palette {n}"
    gct = [tuple(d[13 + i * 3: 16 + i * 3]) for i in range(n)]
    assert gct == PALETTE, "palette mismatch"
    p = 13 + n * 3
    assert d[p:p+3] == b"\x21\xFF\x0B" and d[p+3:p+14] == b"NETSCAPE2.0"
    p += 19
    frames = []
    delay = None
    while d[p] != 0x3B:
        if d[p] == 0x21 and d[p+1] == 0xF9:
            delay = struct.unpack("<H", d[p+4:p+6])[0]
            p += 8
        elif d[p] == 0x2C:
            fx, fy, fw, fh = struct.unpack("<HHHH", d[p+1:p+9])
            assert d[p+9] == 0, "unexpected packed flags"
            mcs = d[p+10]
            p += 11
            chunks = bytearray()
            while d[p] != 0:
                ln = d[p]
                chunks += d[p+1:p+1+ln]
                p += 1 + ln
            p += 1
            idx = lzw_decode(bytes(chunks), mcs)
            assert len(idx) == fw * fh, f"frame {len(frames)}: {len(idx)} != {fw*fh}"
            frames.append(idx)
        else:
            raise ValueError(f"unknown block 0x{d[p]:02x} at {p}")
    p += 1
    assert p == len(d), "trailing bytes"
    return frames, delay


def main():
    frames, delay = parse(sys.argv[1] if len(sys.argv) > 1 else "mr-meeseeks-box-demo.gif")
    print(f"parsed OK: {len(frames)} frames, delay={delay}cs, expected 34")
    assert len(frames) == 34 and delay == 10
    for i in range(34):
        src = render_frame(i)
        assert bytes(frames[i]) == bytes(src), f"frame {i} mismatch"
    print("ALL 34 FRAMES PIXEL-EXACT. GIF verified.")


if __name__ == "__main__":
    main()
