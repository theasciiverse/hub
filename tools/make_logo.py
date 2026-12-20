#!/usr/bin/env python3
"""The wordmark as a transparent PNG (site/img/logo.png), for READMEs.

Drawn from the same half-block LOGO as site/js/site.js, in the header's
green-to-amber gradient, with the slogan in Iosevka Term Medium.

    python3 tools/make_logo.py site/fonts/src/iosevka-term/IosevkaTerm-Medium.ttf site/img/logo.png
"""
from PIL import Image, ImageDraw, ImageFont
import sys
LOGO = ["▄▀█ █▀ █▀▀ █ █ █ █ █▀▀ █▀█ █▀ █▀▀",
        "█▀█ ▄█ █▄▄ █ █ ▀▄▀ ██▄ █▀▄ ▄█ ██▄"]
P = 24                      # one half-block cell, square (2x of the site's 12 px)
font = ImageFont.truetype(sys.argv[1], int(P * 10 / 7.5))
cols = len(LOGO[0])
W = cols * P
tag = "WHERE TEXT COMES ALIVE"
spacing = font.size * 0.32
tag_h = font.size
H = 4 * P + int(P * 0.5) + tag_h + 4
# mask of the blocks
mask = Image.new("L", (W, H), 0); d = ImageDraw.Draw(mask)
for r, line in enumerate(LOGO):
    for c, ch in enumerate(line):
        top, bot = ch in "▀█", ch in "▄█"
        if top: d.rectangle([c*P, r*2*P, (c+1)*P-1, r*2*P+P-1], fill=255)
        if bot: d.rectangle([c*P, r*2*P+P, (c+1)*P-1, r*2*P+2*P-1], fill=255)
# horizontal gradient: green-hi, green at 45 %, amber
def lerp(a, b, t): return tuple(round(a[i] + (b[i]-a[i])*t) for i in range(3))
gh, g, am = (0x7f,0xdc,0x5e), (0x5f,0xbf,0x45), (0xff,0xb0,0x00)
grad = Image.new("RGBA", (W, H))
for x in range(W):
    t = x / (W - 1)
    col = lerp(gh, g, t/0.45) if t < 0.45 else lerp(g, am, (t-0.45)/0.55)
    ImageDraw.Draw(grad).line([(x, 0), (x, H)], fill=col + (255,))
out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
out.paste(grad, (0, 0), mask)
# slogan, letter-spaced, in the site's dim gray
d = ImageDraw.Draw(out); x = 0; y = 4*P + int(P*0.5)
for ch in tag:
    d.text((x, y), ch, font=font, fill=(0x8a, 0x94, 0x9e, 255))
    x += font.getlength(ch) + spacing
out.save(sys.argv[2], optimize=True)
print(out.size)
