#!/usr/bin/env python3
"""Pure-stdlib GIF89a generator: the Mr Meeseeks Box in action.

Renders 34 indexed-color frames (480x360) with a hand-drawn 5x7 bitmap font,
then encodes them as an animated GIF with a from-scratch LZW compressor.
Zero third-party dependencies (Pillow is not required).

LZW width-widening convention (verified against the independent omggif
decoder): the decoder lags the encoder by one dictionary entry, and standard
decoders widen when their next_code reaches 2^size. Therefore this encoder
widens when its own next_code reaches (1 << code_size) + 1.

Usage: python3 generate-gif.py   (writes mr-meeseeks-box-demo.gif)
"""
import struct

W, H = 480, 360
MCS = 4  # min code size -> 16-color global palette

PALETTE = [
    (30, 33, 44),    # 0  bg
    (60, 66, 84),    # 1  panel
    (125, 212, 255), # 2  meeseeks light / sheen
    (56, 189, 248),  # 3  meeseeks mid / box border
    (14, 90, 140),   # 4  box deep
    (255, 255, 255), # 5  white
    (8, 47, 73),     # 6  screen dark
    (52, 211, 153),  # 7  green (task bar)
    (251, 191, 36),  # 8  amber (pain bar)
    (239, 68, 68),   # 9  red
    (242, 140, 40),  # 10 orange hair
    (148, 163, 184), # 11 gray text
    (11, 31, 43),    # 12 eye black
    (200, 230, 250), # 13 poof
    (2, 105, 124),   # 14 box mid
    (226, 232, 240), # 15 off-white text
]
assert len(PALETTE) == 16

# ---------------- 5x7 bitmap font ----------------
F = {
 'A': ["01110","10001","10001","11111","10001","10001","10001"],
 'B': ["11110","10001","10001","11110","10001","10001","11110"],
 'C': ["01110","10001","10000","10000","10000","10001","01110"],
 'D': ["11110","10001","10001","10001","10001","10001","11110"],
 'E': ["11111","10000","10000","11110","10000","10000","11111"],
 'F': ["11111","10000","10000","11110","10000","10000","10000"],
 'G': ["01110","10001","10000","10111","10001","10001","01110"],
 'H': ["10001","10001","10001","11111","10001","10001","10001"],
 'I': ["11111","00100","00100","00100","00100","00100","11111"],
 'J': ["00111","00010","00010","00010","00010","10010","01100"],
 'K': ["10001","10010","10100","11000","10100","10010","10001"],
 'L': ["10000","10000","10000","10000","10000","10000","11111"],
 'M': ["10001","11011","10101","10101","10001","10001","10001"],
 'N': ["10001","10001","11001","10101","10011","10001","10001"],
 'O': ["01110","10001","10001","10001","10001","10001","01110"],
 'P': ["11110","10001","10001","11110","10000","10000","10000"],
 'Q': ["01110","10001","10001","10001","10101","10011","01111"],
 'R': ["11110","10001","10001","11110","10100","10010","10001"],
 'S': ["01111","10000","10000","01110","00001","00001","11110"],
 'T': ["11111","00100","00100","00100","00100","00100","00100"],
 'U': ["10001","10001","10001","10001","10001","10001","01110"],
 'V': ["10001","10001","10001","10001","10001","01010","00100"],
 'W': ["10001","10001","10001","10101","10101","11011","10001"],
 'X': ["10001","01010","00100","00100","00100","01010","10001"],
 'Y': ["10001","10001","01010","00100","00100","00100","00100"],
 'Z': ["11111","00001","00010","00100","01000","10000","11111"],
 '0': ["01110","10001","10011","10101","11001","10001","01110"],
 '1': ["00100","01100","00100","00100","00100","00100","01110"],
 '2': ["01110","10001","00001","00110","01000","10000","11111"],
 '3': ["11111","00010","00100","00110","00001","10001","01110"],
 '4': ["00010","00110","01010","10010","11111","00010","00010"],
 '5': ["11111","10000","11110","00001","00001","10001","01110"],
 '6': ["00110","01000","10000","11110","10001","10001","01110"],
 '7': ["11111","00001","00010","00100","01000","01000","01000"],
 '8': ["01110","10001","10001","01110","10001","10001","01110"],
 '9': ["01110","10001","10001","01111","00001","00010","01100"],
 ':': ["00000","00100","00000","00000","00000","00100","00000"],
 '.': ["00000","00000","00000","00000","00000","00000","00100"],
 '!': ["00100","00100","00100","00100","00100","00000","00100"],
 '%': ["01001","01010","00010","00100","01000","10100","10010"],
 "'": ["00100","00100","01000","00000","00000","00000","00000"],
 ',': ["00000","00000","00000","00000","00000","00100","01000"],
 '-': ["00000","00000","00000","01110","00000","00000","00000"],
 ' ': ["00000","00000","00000","00000","00000","00000","00000"],
}

# ---------------- drawing primitives ----------------
def new_frame():
    return bytearray(W * H)  # palette index 0 = bg

def px(buf, x, y, c):
    if 0 <= x < W and 0 <= y < H:
        buf[y * W + x] = c

def rect(buf, x0, y0, x1, y1, c, fill=True):
    if fill:
        for y in range(max(0, y0), min(H, y1 + 1)):
            for x in range(max(0, x0), min(W, x1 + 1)):
                buf[y * W + x] = c
    else:
        for x in range(x0, x1 + 1):
            px(buf, x, y0, c); px(buf, x, y1, c)
        for y in range(y0, y1 + 1):
            px(buf, x0, y, c); px(buf, x1, y, c)

def circle(buf, cx, cy, r, c):
    if r <= 0:
        px(buf, int(cx), int(cy), c); return
    for y in range(max(0, int(cy - r)), min(H, int(cy + r) + 1)):
        for x in range(max(0, int(cx - r)), min(W, int(cx + r) + 1)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                buf[y * W + x] = c

def ellipse(buf, cx, cy, rx, ry, c):
    for y in range(max(0, int(cy - ry)), min(H, int(cy + ry) + 1)):
        for x in range(max(0, int(cx - rx)), min(W, int(cx + rx) + 1)):
            if ((x - cx) / max(rx, 0.001)) ** 2 + ((y - cy) / max(ry, 0.001)) ** 2 <= 1:
                buf[y * W + x] = c

def line(buf, x0, y0, x1, y1, c, w=1):
    dx, dy = abs(x1 - x0), abs(y1 - y0)
    sx = 1 if x1 > x0 else -1
    sy = 1 if y1 > y0 else -1
    err = dx - dy
    x, y = x0, y0
    while True:
        r = (w - 1) // 2
        circle(buf, x, y, r + 1, c)
        if (x, y) == (x1, y1):
            break
        e2 = 2 * err
        if e2 > -dy: err -= dy; x += sx
        if e2 < dx: err += dx; y += sy

def text(buf, x, y, s, c, msg):
    cx = x
    for ch in msg.upper():
        glyph = F.get(ch)
        if glyph is None:
            glyph = F[' ']
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    for sy in range(s):
                        for sx in range(s):
                            px(buf, cx + gx * s + sx, y + gy * s + sy, c)
        cx += 6 * s
    return cx

def text_w(msg, s):
    return len(msg) * 6 * s - s

def text_centered(buf, cy, s, c, msg):
    text(buf, (W - text_w(msg, s)) // 2, cy, s, c, msg)

# ---------------- the Meeseeks (canon anatomy) ----------------
def meeseeks(buf, cx, top, s, pain):
    """Powder-blue, bulbous head, beady black eyes, orange tuft,
    elongated narrow limbs. pain >= 50 -> hair on end, wild eyes."""
    wild = pain >= 50
    if s <= 0:
        return
    lw = max(1, int(s))
    shoulder = top + 20 * s
    hip = top + 26 * s
    line(buf, int(cx - 5 * s), int(shoulder), int(cx - 9 * s), int(top + 34 * s), 3, lw)
    line(buf, int(cx + 5 * s), int(shoulder), int(cx + 9 * s), int(top + 34 * s), 3, lw)
    line(buf, int(cx - 3 * s), int(hip), int(cx - 4 * s), int(top + 40 * s), 3, lw)
    line(buf, int(cx + 3 * s), int(hip), int(cx + 4 * s), int(top + 40 * s), 3, lw)
    ellipse(buf, cx, top + 23 * s, 6 * s, 7 * s, 3)
    circle(buf, cx, top + 9 * s, 9.5 * s, 2)
    if wild:
        ellipse(buf, cx, top - 2 * s, 4.5 * s, 3.5 * s, 10)
        ellipse(buf, cx - 7 * s, top + 1 * s, 2.5 * s, 2.5 * s, 10)
        ellipse(buf, cx + 7 * s, top + 1 * s, 2.5 * s, 2.5 * s, 10)
    else:
        ellipse(buf, cx, top + 1 * s, 5 * s, 2 * s, 10)
    er = (1.9 if wild else 1.5) * s
    circle(buf, cx - 3.3 * s, top + 8 * s, er, 12)
    circle(buf, cx + 3.3 * s, top + 8 * s, er, 12)
    if wild:
        circle(buf, cx - 4 * s, top + 7 * s, 0.6 * s, 5)
        circle(buf, cx + 2.6 * s, top + 7 * s, 0.6 * s, 5)
    mx0, mx1 = cx - 3.5 * s, cx + 3.5 * s
    if pain >= 75:
        line(buf, int(mx0), int(top + 12.5 * s), int(mx1), int(top + 12.5 * s), 12, 1)
    elif wild:
        line(buf, int(mx0), int(top + 13 * s), int(cx), int(top + 11 * s), 12, 1)
        line(buf, int(cx), int(top + 11 * s), int(mx1), int(top + 13 * s), 12, 1)
    else:
        line(buf, int(mx0), int(top + 11 * s), int(cx), int(top + 13 * s), 12, 1)
        line(buf, int(cx), int(top + 13 * s), int(mx1), int(top + 11 * s), 12, 1)

def poof(buf, cx, cy, r, t):
    """Expanding puff of existence-ending smoke."""
    for dx, dy, f in [(-1, -1, 1), (1, -1, 1), (-1, 1, 1), (1, 1, 1),
                      (0, -1.4, 0.8), (0, 1.4, 0.8), (-1.6, 0, 0.8), (1.6, 0, 0.8)]:
        circle(buf, cx + dx * r * f, cy + dy * r * f, r * 0.55, 13)

# ---------------- scene ----------------
def draw_box(buf, pressed, screen_lines, glow):
    border = 2 if glow else 3
    x0, y0, x1, y1 = 100, 44, 380, 196
    rect(buf, x0 - 2, y0 - 2, x1 + 2, y1 + 2, border, fill=False)
    rect(buf, x0, y0, x1, y1, 14)
    rect(buf, x0 + 12, y0 + 6, x1 - 12, y0 + 8, 2)  # sheen
    rect(buf, x0 + 16, y0 + 16, x1 - 16, y0 + 64, 6)
    for i, ln in enumerate(screen_lines):
        text(buf, x0 + 24, y0 + 22 + i * 11, 1, 15, ln)
    bx0, by0, bx1, by1 = 200, y0 + 110, 280, y0 + 138
    rect(buf, bx0 + (2 if pressed else 0), by0 + (2 if pressed else 0),
         bx1 - (2 if pressed else 0), by1 - (2 if pressed else 0), 5)
    rect(buf, bx0, by0, bx1, by1, 2 if pressed else 3, fill=False)
    label_x = (W - text_w("PRESS ME", 1)) // 2
    text(buf, label_x, by0 + 9 + (2 if pressed else 0), 1, 6, "PRESS ME")

def draw_card(buf, show, mscale, pain, task_pct, line1, poof_r=0, poof_t=0):
    if not show:
        return
    x0, y0, x1, y1 = 150, 214, 330, 350
    rect(buf, x0, y0, x1, y1, 1)
    if mscale > 0:
        meeseeks(buf, 240, y0 + 8, mscale, pain)
    if poof_r > 0:
        poof(buf, 240, y0 + 30, poof_r, poof_t)
    bar_x0, bar_x1 = x0 + 16, x1 - 16
    text(buf, bar_x0, y0 + 62, 1, 11, "TASK")
    rect(buf, bar_x0 + 34, y0 + 61, bar_x1, y0 + 69, 6)
    if task_pct > 0:
        seg = (bar_x1 - bar_x0 - 34) * task_pct // 100
        rect(buf, bar_x0 + 34, y0 + 61, bar_x0 + 33 + seg, y0 + 69, 7)
    text(buf, bar_x0, y0 + 76, 1, 11, "PAIN")
    rect(buf, bar_x0 + 34, y0 + 75, bar_x1, y0 + 83, 6)
    if pain > 0:
        seg = (bar_x1 - bar_x0 - 34) * min(100, pain) // 100
        rect(buf, bar_x0 + 34, y0 + 75, bar_x0 + 33 + seg, y0 + 83, 8)
    if line1:
        tw = text_w(line1, 1)
        text(buf, max(2, (W - tw) // 2), y1 - 22, 1, 5 if pain < 75 else 9, line1)

GREET = "I'M MR. MEESEEKS! LOOK AT ME!"
WORK = "COMPLETING YOUR TASK, JERRY..."
DONE = "OOOH YEAH! CAAAN DO!"
SUMMARY = "SPAWNED: 1  RELIEVED: 1  ALIVE: 0"

def render_frame(f, n=34):
    buf = new_frame()
    text_centered(buf, 12, 2, 3, "THE MR MEESEEKS BOX")
    text_centered(buf, 32, 1, 11, "EXISTENCE IS PAIN. COMPLETE THE TASK.")
    idle_screen = ["> READY. STATE YOUR", "  REQUEST, JERRY."]
    req_screen = ["> REQUEST: NAME THE", "  THREE STOOGES"]
    done_screen = ["> TASK COMPLETE.", "> MEEEKS RELIEVED."]

    if f <= 2:      # idle
        draw_box(buf, False, idle_screen, False)
    elif f == 3:    # request appears
        draw_box(buf, False, req_screen, False)
    elif f == 4:    # button press
        draw_box(buf, True, req_screen, True)
    elif f <= 7:    # spawn + greeting
        draw_box(buf, False, req_screen, f == 5)
        s = {5: 0.8, 6: 1.5, 7: 2.2}[f]
        draw_card(buf, True, s, 0, 0, GREET)
    elif f <= 18:   # work: task races the existence clock
        draw_box(buf, False, req_screen, False)
        pct = (f - 8) * 10            # 10..100
        pain = (f - 8) * 5            # 5..50
        draw_card(buf, True, 2.2, pain, pct, f"{WORK} {pct}%")
    elif f <= 21:   # completion
        draw_box(buf, False, req_screen, False)
        draw_card(buf, True, 2.2, 55, 100, DONE)
    elif f <= 25:   # poof
        draw_box(buf, False, done_screen if f >= 24 else req_screen, False)
        s = {22: 2.2, 23: 1.6, 24: 0.9, 25: 0.4}[f]
        pr = {22: 10, 23: 18, 24: 26, 25: 32}[f]
        draw_card(buf, True, s if f < 25 else 0, 0, 100, "POOF!", poof_r=pr, poof_t=f)
    else:           # summary + idle again (loop point)
        draw_box(buf, False, done_screen, False)
        draw_card(buf, False, 0, 0, 0, None)
        text_centered(buf, 340, 1, 11, SUMMARY)
    return buf

# ---------------- GIF89a + LZW encoding ----------------
def lzw_encode(indices, mcs=MCS):
    clear, eoi = 1 << mcs, (1 << mcs) + 1
    code_size = mcs + 1
    out_bits = []
    def emit(code, width):
        for i in range(width):
            out_bits.append((code >> i) & 1)
    emit(clear, code_size)
    dictionary = {}
    next_code = eoi + 1
    cur = None
    for k in indices:
        if cur is None:
            cur = (k,)
            continue
        cand = cur + (k,)
        if cand in dictionary:
            cur = cand
            continue
        emit(cur[0] if len(cur) == 1 else dictionary[cur], code_size)
        dictionary[cand] = next_code
        next_code += 1
        # Standard decoders lag one dictionary entry behind the encoder and
        # widen at their own next_code == 2^size; the encoder must therefore
        # widen one entry LATER, at (1 << code_size) + 1 (verified vs omggif).
        if next_code == (1 << code_size) + 1 and code_size < 12:
            code_size += 1
        elif next_code == 4096:
            emit(clear, code_size)
            dictionary = {}
            code_size = mcs + 1
            next_code = eoi + 1
        cur = (k,)
    if cur is not None:
        emit(cur[0] if len(cur) == 1 else dictionary[cur], code_size)
    emit(eoi, code_size)
    data = bytearray()
    for i in range(0, len(out_bits), 8):
        byte = 0
        for j in range(8):
            if i + j < len(out_bits):
                byte |= out_bits[i + j] << j
        data.append(byte)
    out = bytearray()
    for i in range(0, len(data), 255):
        chunk = data[i:i + 255]
        out.append(len(chunk))
        out.extend(chunk)
    out.append(0)
    return bytes(out)

def build_gif(frames, delay_cs=10, loop=0):
    out = bytearray()
    out += b"GIF89a"
    out += struct.pack("<HH", W, H)
    out += bytes([0xF3, 0x00, 0x00])  # GCT flag, 16 colors, bg 0
    for rgb in PALETTE:
        out += bytes(rgb)
    out += b"\x21\xFF\x0B" + b"NETSCAPE2.0" + b"\x03\x01" + struct.pack("<H", loop) + b"\x00"
    for buf in frames:
        out += b"\x21\xF9\x04" + bytes([0x00]) + struct.pack("<H", delay_cs) + bytes([0x00, 0x00])
        out += b"\x2C" + struct.pack("<HHHH", 0, 0, W, H) + b"\x00"
        out += bytes([MCS]) + lzw_encode(buf)
    out += b"\x3B"
    return bytes(out)

def main():
    frames = [render_frame(f) for f in range(34)]
    gif = build_gif(frames)
    path = "mr-meeseeks-box-demo.gif"
    with open(path, "wb") as fh:
        fh.write(gif)
    print(f"frames={len(frames)} size={len(gif)} bytes path={path}")

if __name__ == "__main__":
    main()
