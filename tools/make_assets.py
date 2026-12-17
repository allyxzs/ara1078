#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic)."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TITLE = 'ARA 1078 · Bridge Guardian'; HEADLINE = 'Structural risk matrix · inspection priority'
ACCENT = '#ff5a5a'; ACCENT2 = '#ff8a5a'; HERO = 'matrix'
CARDS = [('MEAN RISK', '5.86 / 10'), ('CRITICAL', '1'), ('WORST', 'PONTE AURORA')]; BIG = '8.02 / 10'; BIGLABEL = 'OVERALL RISK · CRITICAL'
def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (8, 12, 20)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(8+int(8*y/H), 12+int(12*y/H), 20+int(18*y/H)))
    d.ellipse([-200, -240, 440, 300], fill=hx(ACCENT)+(52,))
    d.ellipse([840, 440, 1380, 920], fill=hx(ACCENT2)+(42,))
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255,255,255,18), outline=(255,255,255,45))
    d.text((72, 50), TITLE, font=font(26, True), fill=(240,248,255))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i*72
        d.rounded_rectangle([x, 36, x+60, 92], 28, fill=hx(ACCENT) if i == 0 else (255,255,255,20))
        d.text((x+16, 52), lab, font=font(20, True), fill=(6,14,20) if i == 0 else (225,240,250))
    d.text((52, 118), HEADLINE, font=font(30, True), fill=(245,250,255))
    d.rounded_rectangle([48, 180, 700, 690], 32, fill=(255,255,255,16), outline=(255,255,255,50), width=2)
    if HERO == "span":
        # schematic span: towers, cables, deck, sensors, water
        deck_y = 470
        for x in (210, 540):
            d.line([(x, 250), (x, deck_y+90)], fill=hx(ACCENT), width=14)
        for x in range(90, 670, 58):
            top = 250 if x in (210, 540) else 300 + abs(x-375)//4
            d.line([(210 if x < 375 else 540, 255), (x, deck_y)], fill=hx(ACCENT2)+(200,), width=3)
        d.line([(80, deck_y), (670, deck_y)], fill=(255,255,255), width=12)
        d.arc([110, 330, 640, 620], 180, 360, fill=hx(ACCENT), width=8)
        for i, x in enumerate((150, 300, 450, 600)):
            r = 13 + int(4*math.sin(t*6.28 + i))
            d.ellipse([x-r, deck_y-r, x+r, deck_y+r], fill=hx(ACCENT) if i % 2 else (239,68,68), outline=(255,255,255), width=3)
        pts = [(90+i*6, 620+22*math.sin(i/6+t*6)) for i in range(96)]
        d.line(pts, fill=hx(ACCENT2), width=6)
        d.text((96, 226), BIG, font=font(54, True), fill=(255,255,255))
        d.text((98, 290), BIGLABEL, font=font(22, True), fill=hx(ACCENT))
    elif HERO == "guide":
        # crossing steps + warning diamond + checklist
        d.polygon([(374, 215), (440, 300), (374, 385), (308, 300)], fill=hx(ACCENT), outline=(255,255,255))
        d.text((362, 262), "!", font=font(64, True), fill=(20,14,2))
        steps = ["1", "2", "3"]
        for i, s in enumerate(steps):
            x = 130 + i*200; y = 470
            d.ellipse([x-42, y-42, x+42, y+42], fill=hx(ACCENT) if i == 1 else (255,255,255,30), outline=hx(ACCENT), width=4)
            d.text((x-11, y-24), s, font=font(40, True), fill=(20,14,2) if i == 1 else (255,255,255))
            if i < 2: d.line([(x+48, y), (x+152, y)], fill=hx(ACCENT2), width=6)
        for i in range(3):
            y = 560 + i*40
            d.rounded_rectangle([120, y, 148, y+28], 8, outline=hx(ACCENT), width=3)
            if i < 2: d.line([(126, y+14), (134, y+22), (144, y+6)], fill=hx(ACCENT), width=4)
            d.rounded_rectangle([166, y+6, 166+int((420-60*i)*(0.8+0.2*t)), y+22], 8, fill=(255,255,255,90))
        d.text((96, 226), BIG, font=font(54, True), fill=(255,255,255))
        d.text((98, 290), BIGLABEL, font=font(22, True), fill=hx(ACCENT))
    elif HERO == "map":
        river = [(110,650),(220,540),(320,560),(420,440),(520,460),(620,320)]
        d.line(river, fill=hx(ACCENT), width=18, joint="curve")
        d.line([(320,560),(300,400),(370,260)], fill=hx(ACCENT2), width=10, joint="curve")
        d.line([(520,460),(560,580),(650,620)], fill=hx(ACCENT2), width=10, joint="curve")
        places = [(110,650),(320,560),(420,440),(620,320),(370,260),(560,580)]
        cols = [(34,197,94),(250,204,21),(250,204,21),(34,197,94),(239,68,68),(239,68,68)]
        for i, (x, y) in enumerate(places):
            r = 17 + int(3*math.sin(t*6.28+i))
            d.ellipse([x-r, y-r, x+r, y+r], fill=cols[i], outline=(255,255,255), width=3)
            d.line([(x-26, y), (x+26, y)], fill=(255,255,255,220), width=5)
        d.text((96, 226), BIG, font=font(54, True), fill=(255,255,255))
        d.text((98, 290), BIGLABEL, font=font(22, True), fill=hx(ACCENT))
    else:  # matrix
        risks = [("CORROSION",(239,68,68),8.5),("CRACKS",(249,115,22),7.9),("OVERLOAD",(250,204,21),9.0),("FLOOD",(56,189,248),6.5)]
        for i, (lab, col, v) in enumerate(risks):
            x = 90 + (i % 2)*300; y = 230 + (i//2)*215
            d.rounded_rectangle([x, y, x+272, y+180], 24, fill=(255,255,255,18), outline=col+(230,), width=3)
            d.ellipse([x+24, y+24, x+74, y+74], fill=col)
            d.text((x+92, y+36), lab, font=font(23, True), fill=(255,255,255))
            d.rounded_rectangle([x+24, y+108, x+248, y+132], 12, fill=(255,255,255,35))
            d.rounded_rectangle([x+24, y+108, x+24+224*v/10*(0.85+0.15*t), y+132], 12, fill=col)
            d.text((x+24, y+142), f"{v:.1f} / 10", font=font(22, True), fill=(240,245,255))
    for i, (lab, val) in enumerate(CARDS):
        y = 180 + i*132
        d.rounded_rectangle([732, y, 1152, y+112], 28, fill=(255,255,255,18), outline=(255,255,255,45))
        d.text((762, y+18), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y+48), val, font=font(38, True), fill=(255,255,255))
    d.rounded_rectangle([732, 576, 1152, 690], 28, fill=hx(ACCENT)+(36,), outline=hx(ACCENT)+(160,), width=2)
    d.text((762, 600), BIGLABEL, font=font(20, True), fill=(255,255,255))
    d.text((762, 630), BIG, font=font(34, True), fill=hx(ACCENT))
    return img
def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
if __name__ == "__main__": main()
