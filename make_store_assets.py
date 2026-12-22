#!/usr/bin/env python3
"""Render Agent Bazaar store assets with PIL (no rsvg).

Icon approximates ~/workspace/agent-bazaar/icon.svg manually:
dark-violet rounded square, amber->pink->violet bazaar-roof shape,
dark face circle with white eyes/smile, antenna with amber dot.
Outputs PNGs to store-assets/ + www/ icons, and base64 copies to
android/assets-src/*.png.b64 (workflow materializes PNGs from text).
Screenshots/feature graphic are labeled preview mockups — replace
with real device captures before production.
"""
import base64
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.expanduser("~/workspace/agent-bazaar-play")
STORE = os.path.join(ROOT, "store-assets")
WWW = os.path.join(ROOT, "www")
B64 = os.path.join(ROOT, "android", "assets-src")
IVORY = (247, 240, 225)
INK = (18, 51, 50)
SAFFRON = (242, 160, 7)
CORAL = (228, 87, 46)
TEAL = (14, 124, 116)
DARK = (11, 6, 32)


def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def gradient(w, h, stops=((245, 158, 11), (236, 72, 153), (139, 92, 246))):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for x in range(w):
        t = x / max(w - 1, 1)
        c = lerp(stops[0], stops[1], t * 2) if t < 0.55 else lerp(stops[1], stops[2], (t - 0.55) / 0.45)
        for y in range(h):
            px[x, y] = c
    return img


def draw_icon(size=512, maskable=False):
    s = size / 512
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # background: vertical dark-violet gradient, rounded (full-bleed if maskable)
    bg = Image.new("RGB", (size, size))
    bp = bg.load()
    for y in range(size):
        c = lerp((29, 15, 69), DARK, y / max(size - 1, 1))
        for x in range(size):
            bp[x, y] = c
    if maskable:
        img.paste(bg, (0, 0))
        pad = int(52 * s)
    else:
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(110 * s), fill=255)
        img.paste(bg, (0, 0), mask)
        pad = 0
    # bazaar roof / house shape with gradient fill (scaled into safe zone if maskable)
    inner = size - 2 * pad
    def P(x, y):
        return (pad + x * inner / 512, pad + y * inner / 512)
    roof = [P(70, 215), P(256, 80), P(442, 215), P(395, 215), P(395, 425), P(117, 425), P(117, 215)]
    rmask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(rmask).polygon(roof, fill=255)
    img.paste(gradient(size, size), (0, 0), rmask)
    d = ImageDraw.Draw(img)
    # antenna
    d.line([P(256, 84), P(256, 44)], fill=(245, 158, 11), width=max(2, int(16 * inner / 512)))
    cx, cy = P(256, 36)
    r = 17 * inner / 512
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 158, 11))
    # face
    cx, cy = P(256, 318)
    r = 72 * inner / 512
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=DARK)
    for ex in (230, 282):
        exx, eyy = P(ex, 306)
        er = 17 * inner / 512
        d.ellipse([exx - er, eyy - er, exx + er, eyy + er], fill=(255, 255, 255))
    # smile arc
    box = [P(228, 322), P(284, 374)]
    d.arc([box[0][0], box[0][1], box[1][0], box[1][1]], start=15, end=165,
          fill=(255, 255, 255), width=max(2, int(13 * inner / 512)))
    return img


def stripes(d, w, y0=0, h=54):
    cols = [CORAL, (255, 250, 240), TEAL, (255, 250, 240), SAFFRON, (255, 250, 240)]
    x, i = 0, 0
    while x < w:
        d.rectangle([x, y0, min(x + 68, w), y0 + h], fill=cols[i % len(cols)])
        x += 68
        i += 1


def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def feature_graphic(icon):
    img = Image.new("RGB", (1024, 500), IVORY)
    d = ImageDraw.Draw(img)
    stripes(d, 1024, 0, 44)
    img.paste(icon.resize((340, 340)), (56, 104), icon.resize((340, 340)))
    d.text((440, 120), "Agent Bazaar", font=font(76), fill=INK)
    d.text((444, 212), "AI Agents", font=font(52), fill=CORAL)
    for i, line in enumerate(wrap(d, "42 platform-owned agents for jobs, business, study and more — in your language.", font(30, False), 520)):
        d.text((444, 292 + i * 40), line, font=font(30, False), fill=INK)
    d.text((444, 428), "India ₹49–₹129/session · Global tiered pricing", font=font(23), fill=TEAL)
    return img


def screenshot(icon, title, lines, accent):
    img = Image.new("RGB", (1080, 1920), IVORY)
    d = ImageDraw.Draw(img)
    stripes(d, 1080, 0, 64)
    img.paste(icon.resize((300, 300)), (390, 150), icon.resize((300, 300)))
    d.text((540, 520), "Agent Bazaar", font=font(84), fill=INK, anchor="ma")
    d.text((540, 630), "AI AGENTS · PREVIEW", font=font(34), fill=accent, anchor="ma")
    y = 760
    for line in wrap(d, title, font(64), 920):
        d.text((540, y), line, font=font(64), fill=INK, anchor="ma")
        y += 80
    y += 40
    for line in lines:
        d.rounded_rectangle([90, y, 990, y + 128], radius=28, fill=(255, 250, 240), outline=INK, width=4)
        ty = y + 64
        ls = wrap(d, line, font(38, False), 800)
        for j, l in enumerate(ls):
            d.text((540, ty + (j - (len(ls) - 1) / 2) * 46), l, font=font(38, False), fill=INK, anchor="mm")
        y += 168
    d.text((540, 1810), "Preview mockup — real captures before production", font=font(28, False), fill=(90, 107, 104), anchor="ma")
    return img


def main():
    for d in (STORE, WWW, B64):
        os.makedirs(d, exist_ok=True)
    icon = draw_icon(512)
    maskable = draw_icon(512, maskable=True)
    icon.save(os.path.join(STORE, "icon-512.png"))
    maskable.save(os.path.join(STORE, "icon-maskable-512.png"))
    icon.save(os.path.join(WWW, "icon-512.png"))
    maskable.save(os.path.join(WWW, "icon-maskable-512.png"))
    icon.resize((192, 192)).save(os.path.join(WWW, "icon-192.png"))
    feature_graphic(icon).save(os.path.join(STORE, "feature-graphic-1024x500.png"))
    shots = [
        ("42 agents. One bazaar.", ["Jobs · Business · Education · Creator", "Finance · Health · Travel · Tech + more", "Search, favorites, ratings & reviews"], CORAL),
        ("Pay per session, fair price", ["India: ₹49–₹129 per session", "Global country-tiered pricing", "Plus / Pro plans + credit top-ups"], TEAL),
        ("Chat in your language", ["Tamil, Tanglish, Hindi, English + more", "One session = up to 10 messages", "Resume, coding, trips, email & more"], CORAL),
        ("Simple UPI payment", ["Pay by FamPay UPI in your own app", "Send email + UTR for verification", "Access code unlocks your purchase"], TEAL),
    ]
    for i, (title, lines, accent) in enumerate(shots, 1):
        screenshot(icon, title, lines, accent).save(os.path.join(STORE, f"screenshot-{i}-1080x1920.png"))
    for name in ("icon-512.png", "icon-maskable-512.png", "feature-graphic-1024x500.png",
                 "screenshot-1-1080x1920.png", "screenshot-2-1080x1920.png",
                 "screenshot-3-1080x1920.png", "screenshot-4-1080x1920.png"):
        data = open(os.path.join(STORE, name), "rb").read()
        with open(os.path.join(B64, name + ".b64"), "w") as f:
            f.write(base64.encodebytes(data).decode())
        print(name, len(data), "bytes")


if __name__ == "__main__":
    main()
