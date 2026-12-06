"""Build-time renderer: one egg, stretched into a legendary breakfast.

A single jammy egg crowns a crisp rice-and-herb cake with avocado,
chilli crisp, spring onion and sesame — plain kitchen staples, plated
like it matters. Pillow only at build time; main.py never imports this.
"""

import math
import random

from PIL import Image, ImageDraw, ImageFilter

S = 1024
random.seed(1206)


def radial(size, inner, outer):
    img = Image.new("RGB", (size, size), outer)
    d = ImageDraw.Draw(img)
    for r in range(size // 2, 0, -4):
        t = r / (size // 2)
        col = tuple(int(inner[i] + (outer[i] - inner[i]) * t) for i in range(3))
        d.ellipse([size // 2 - r, size // 2 - r, size // 2 + r, size // 2 + r],
                  fill=col)
    return img


def blob(d, cx, cy, rx, ry, fill, wobble=0.12, seed=1):
    rnd = random.Random(seed)
    pts = []
    for a in range(0, 360, 6):
        t = math.radians(a)
        k = 1 + wobble * math.sin(3 * t + seed) + rnd.uniform(-0.03, 0.03)
        pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
    d.polygon(pts, fill=fill)


def main():
    # Warm wooden table.
    img = Image.new("RGB", (S, S), (112, 74, 48))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(0, S, 128):
        d.rectangle([0, y, S, y + 3], fill=(86, 54, 34, 255))
        for _ in range(46):
            gy = y + random.randint(6, 122)
            gx = random.randint(0, S - 180)
            d.line([(gx, gy), (gx + random.randint(60, 180), gy + random.randint(-3, 3))],
                   fill=(128, 88, 56, 90), width=2)
    # Linen napkin under the plate.
    d.rounded_rectangle([96, 120, 928, 920], 26, fill=(226, 214, 192, 255))
    for x in range(120, 920, 26):
        d.line([(x, 128), (x, 912)], fill=(206, 192, 168, 120), width=2)

    # Plate with soft shadow.
    shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse([150, 168, 886, 904], fill=(40, 24, 12, 130))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
                                    shadow.filter(ImageFilter.GaussianBlur(18))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    plate = radial(720, (252, 250, 244), (214, 208, 196))
    mask = Image.new("L", (720, 720), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, 720, 720], fill=255)
    img.paste(plate, (152, 152), mask)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([196, 196, 828, 828], outline=(196, 188, 172, 255), width=3)
    d.ellipse([232, 232, 792, 792], outline=(226, 220, 206, 255), width=2)

    cx = cy = 512
    # Crisp golden rice cake (leftover rice + the egg white's help).
    blob(d, cx, cy + 26, 252, 238, (198, 138, 62, 255), seed=3)
    blob(d, cx, cy + 14, 238, 224, (222, 164, 82, 255), seed=5)
    for _ in range(420):
        a, rr = random.uniform(0, 6.28), random.uniform(0, 215)
        x, y = cx + rr * math.cos(a), cy + 14 + rr * 0.92 * math.sin(a)
        tone = random.choice([(240, 196, 110), (206, 146, 66), (188, 122, 52)])
        d.ellipse([x - 7, y - 3, x + 7, y + 3], fill=tone + (255,))
    # Avocado fan.
    for i, ang in enumerate(range(-52, 58, 18)):
        t = math.radians(ang - 90)
        ax, ay = cx + 168 * math.cos(t), cy + 158 * math.sin(t) + 10
        d.ellipse([ax - 58, ay - 26, ax + 58, ay + 26], fill=(86, 138, 62, 255))
        d.ellipse([ax - 48, ay - 19, ax + 48, ay + 19], fill=(150, 196, 104, 255))
        d.ellipse([ax - 34, ay - 12, ax + 34, ay + 12], fill=(196, 226, 140, 255))
    # The one egg: glossy white, jammy yolk.
    blob(d, cx, cy - 6, 168, 142, (255, 252, 244, 255), wobble=0.16, seed=7)
    blob(d, cx - 8, cy - 14, 150, 124, (255, 255, 250, 255), wobble=0.14, seed=9)
    yolk = radial(196, (255, 196, 64), (232, 128, 24))
    ymask = Image.new("L", (196, 196), 0)
    ImageDraw.Draw(ymask).ellipse([0, 0, 196, 196], fill=255)
    img.paste(yolk, (cx - 98, cy - 112), ymask)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([cx - 62, cy - 92, cx - 8, cy - 58], fill=(255, 236, 180, 190))
    # Chilli crisp, sesame, spring onion, herbs.
    for _ in range(90):
        a, rr = random.uniform(0, 6.28), random.uniform(40, 230)
        x, y = cx + rr * math.cos(a), cy + rr * 0.9 * math.sin(a)
        d.ellipse([x - 5, y - 3, x + 5, y + 3],
                  fill=random.choice([(196, 44, 30), (224, 84, 36), (160, 32, 24)]) + (255,))
    for _ in range(130):
        a, rr = random.uniform(0, 6.28), random.uniform(30, 240)
        x, y = cx + rr * math.cos(a), cy + rr * 0.9 * math.sin(a)
        d.ellipse([x - 4, y - 2, x + 4, y + 2], fill=(250, 240, 214, 255))
    for _ in range(70):
        a, rr = random.uniform(0, 6.28), random.uniform(60, 245)
        x, y = cx + rr * math.cos(a), cy + rr * 0.9 * math.sin(a)
        d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=(64, 148, 72, 255), width=3)
    for _ in range(26):
        a, rr = random.uniform(0, 6.28), random.uniform(120, 250)
        x, y = cx + rr * math.cos(a), cy + rr * 0.9 * math.sin(a)
        d.ellipse([x - 16, y - 7, x + 16, y + 7], fill=(52, 128, 64, 235))
    # Steam curls.
    for sx in (cx - 120, cx, cx + 120):
        pts = [(sx + 26 * math.sin((y - 90) / 46), y) for y in range(96, 300, 8)]
        d.line(pts, fill=(255, 255, 255, 120), width=9)
    img.filter(ImageFilter.GaussianBlur(0.6)).save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
