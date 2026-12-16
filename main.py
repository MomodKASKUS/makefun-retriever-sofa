#!/usr/bin/env python3
"""Editorial cartoon, drawn pixel by pixel with the standard library only:
a golden retriever sitting proudly in the middle of an exploded sofa
cushion, white fluff everywhere, wearing total innocence. Writes entry.png."""
import os, struct, zlib, math, random

W, H = 1200, 900
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0,y0), min(H,y1)):
        for x in range(max(0,x0), min(W,x1)):
            set_px(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy-ry), int(cy+ry)+1):
        for x in range(int(cx-rx), int(cx+rx)+1):
            if ((x-cx)/rx)**2 + ((y-cy)/ry)**2 <= 1:
                set_px(x, y, c)

def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)

def line(x0, y0, x1, y1, c, w=5):
    steps = max(abs(x1-x0), abs(y1-y0), 1)
    for i in range(steps+1):
        x = int(x0 + (x1-x0)*i/steps); y = int(y0 + (y1-y0)*i/steps)
        circle(x, y, w//2, c)

def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys)+1):
        xs = []
        for (x0,y0),(x1,y1) in zip(points, points[1:]+points[:1]):
            if y0 == y1: continue
            if min(y0,y1) <= y < max(y0,y1):
                xs.append(int(x0 + (y-y0)*(x1-x0)/(y1-y0)))
        xs.sort()
        for a,b in zip(xs[::2], xs[1::2]):
            for x in range(a, b+1): set_px(x, y, c)

def fluff(cx, cy, r, rng):
    for _ in range(7):
        circle(cx+rng.randint(-r,r), cy+rng.randint(-r//2,r//2), rng.randint(r//2,r), (252,250,246))
    circle(cx, cy, r//2, (255,255,255))

def draw():
    rng = random.Random(42)
    rect(0,0,W,640,(243,231,213))          # wall
    rect(0,640,W,H,(196,154,112))          # floor
    for x in range(0,W,150): line(x,640,x-60,H,(178,138,98),3)
    ellipse(600,790,470,70,(170,128,88))   # rug shadow
    # sofa
    rect(150,330,1050,640,(62,110,116))    # back
    rect(150,330,1050,380,(74,128,134))
    rect(110,430,250,700,(52,96,102))      # arms
    rect(950,430,1090,700,(52,96,102))
    ellipse(180,445,70,45,(74,128,134)); ellipse(1020,445,70,45,(74,128,134))
    rect(230,560,970,700,(70,122,128))     # seat base
    rect(250,470,470,580,(84,140,146))     # left cushion, intact
    rect(730,470,950,580,(84,140,146))     # right cushion, intact
    # exploded middle cushion: two torn halves with zigzag seams
    poly([(470,580),(470,480),(540,520),(575,470),(600,540),(610,580)],(96,156,162))
    poly([(730,580),(730,480),(665,520),(630,470),(605,540),(595,580)],(96,156,162))
    for i in range(9):  # burst seam stitches flying
        x=500+i*25; line(x,470-(i%3)*18,x+12,452-(i%3)*18,(40,60,64),4)
    # fluff drifts everywhere
    for _ in range(46):
        fluff(rng.randint(90,1110), rng.randint(300,830), rng.randint(14,42), rng)
    for _ in range(16):
        fluff(rng.randint(380,820), rng.randint(430,640), rng.randint(24,54), rng)
    # golden retriever, planted proudly in the wreckage
    gold=(222,164,84); dark=(196,132,58); cream=(246,214,160)
    ellipse(760,620,120,42,dark)           # tail
    ellipse(600,560,150,140,gold)          # body
    ellipse(600,610,105,95,cream)          # chest
    ellipse(500,680,52,30,gold); ellipse(700,680,52,30,gold)  # paws
    for dx in (-18,0,18):
        line(500+dx,668,500+dx,692,(150,100,50),4)
        line(700+dx,668,700+dx,692,(150,100,50),4)
    ellipse(478,330,52,105,dark)           # ears
    ellipse(722,330,52,105,dark)
    circle(600,330,128,gold)               # head
    ellipse(600,405,78,58,cream)           # muzzle
    ellipse(600,382,30,20,(52,38,34))      # nose
    line(600,400,600,425,(120,84,50),5)    # mouth, perfectly straight
    line(565,438,635,438,(120,84,50),5)
    # calm, half-closed eyes looking sideways: nothing happened
    ellipse(540,318,26,15,(255,255,255)); ellipse(660,318,26,15,(255,255,255))
    circle(552,320,11,(40,30,26)); circle(672,320,11,(40,30,26))
    line(512,300,568,292,(150,100,50),7)   # raised innocent brows
    line(632,292,688,300,(150,100,50),7)
    ellipse(600,215,60,26,cream)           # forehead blaze
    fluff(600,205,34,rng)                  # fluff hat he has not noticed
    fluff(492,430,26,rng); fluff(716,452,22,rng)
    # torn cushion flaps either side of him, seam burst wide open
    poly([(330,700),(430,560),(470,640),(420,720)],(96,156,162))
    poly([(870,700),(775,560),(735,640),(785,720)],(96,156,162))
    for i in range(5):
        line(415+i*8,585+i*22,438+i*8,600+i*22,(40,60,64),4)
        line(790-i*8,585+i*22,767-i*8,600+i*22,(40,60,64),4)
    # a few feathers of fluff still falling
    for x,y in [(300,220),(880,180),(980,300),(220,360),(760,120)]:
        fluff(x,y,20,rng)

def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag+data) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))

def validate(data):
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    assert len(data) > 10000
    # IHDR must declare the intended 1200x900 canvas
    assert struct.unpack(">II", data[16:24]) == (W, H)
    return data

def main():
    draw()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    with open(path, "wb") as fh:
        fh.write(validate(png_bytes()))
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
