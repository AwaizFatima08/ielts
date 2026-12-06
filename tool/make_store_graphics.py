"""Draw the store icon and feature graphic (no exam wordmark). Run: python3 tool/make_store_graphics.py"""
import math
from PIL import Image, ImageDraw, ImageFont

OUT = 'store-assets/'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
NAVY, DEEP, CREAM = (27, 53, 87), (15, 42, 74), (255, 246, 232)
SUN, CORAL, TEAL, LILAC = (255, 209, 102), (255, 107, 107), (72, 202, 190), (178, 150, 255)
SKILLS = [CORAL, TEAL, SUN, LILAC]  # Listening, Reading, Writing, Speaking
SS = 4


def gradient(w, h, top, bottom):
    img = Image.new('RGB', (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return img


def mark(size):
    """Timer ring with four skill dots around a score disc showing 9."""
    s = size * SS
    img = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = s / 2
    r_ring, w_ring = s * 0.43, s * 0.055
    d.ellipse([c - r_ring, c - r_ring, c + r_ring, c + r_ring], outline=(255, 255, 255, 70), width=int(w_ring))
    d.arc([c - r_ring, c - r_ring, c + r_ring, c + r_ring], start=-90, end=225, fill=SUN, width=int(w_ring))
    for i, col in enumerate(SKILLS):
        a = math.radians(-45 + 90 * i)
        x, y = c + r_ring * math.cos(a), c + r_ring * math.sin(a)
        rr = s * 0.062
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=col, outline=DEEP, width=int(s * 0.012))
    r_disc = s * 0.31
    d.ellipse([c - r_disc, c - r_disc, c + r_disc, c + r_disc], fill=CREAM)
    f = ImageFont.truetype(BOLD, int(s * 0.42))
    d.text((c, c + s * 0.01), '9', font=f, fill=NAVY, anchor='mm')
    return img.resize((size, size), Image.LANCZOS)


def icon():
    bg = gradient(512, 512, (36, 82, 130), DEEP).convert('RGBA')
    bg.alpha_composite(mark(512))
    bg.convert('RGB').save(OUT + 'icon-512.png')


def feature():
    w, h = 1024, 500
    bg = gradient(w, h, DEEP, (37, 89, 138)).convert('RGBA')
    m = mark(340)
    bg.alpha_composite(m, (70, 80))
    d = ImageDraw.Draw(bg)
    d.text((450, 135), 'English Test', font=ImageFont.truetype(BOLD, 62), fill=CREAM, anchor='lm')
    d.text((450, 205), 'Simulator', font=ImageFont.truetype(BOLD, 62), fill=CREAM, anchor='lm')
    d.text((452, 270), 'Mock tests · Real timers · Band estimates', font=ImageFont.truetype(REG, 25), fill=SUN, anchor='lm')
    x = 452
    for name, col in zip(['Listening', 'Reading', 'Writing', 'Speaking'], SKILLS):
        f = ImageFont.truetype(BOLD, 21)
        tw = d.textlength(name, font=f)
        d.rounded_rectangle([x, 320, x + tw + 28, 362], radius=21, fill=col)
        d.text((x + 14, 341), name, font=f, fill=DEEP, anchor='lm')
        x += tw + 28 + 12
    bg.convert('RGB').save(OUT + 'feature-graphic-1024x500.png')


if __name__ == '__main__':
    icon()
    feature()
