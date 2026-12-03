"""Bina storyboard 10 babak untuk animasi promosi P.A.K.A.R (9:16)."""
import sys, os, textwrap, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

A = sys.argv[1]            # folder aset
OUT = sys.argv[2]          # folder output
os.makedirs(OUT, exist_ok=True)
W, H = 540, 960
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s, b=True): return ImageFont.truetype(B if b else R, s)

def ch(name):
    return Image.open(f"{A}/02_Watak/{name}").convert("RGBA")
PIXEL = ch("00_Ejen_PIXEL_Zaf_Ketua_Teras.png")
KONSOL = ch("01_Ejen_KONSOL_Danial_AI_Game_Builder.png")
PALET = ch("02_Ejen_PALET_Aira_Creative_Visual.png")
MINDA = ch("03_Ejen_MINDA_Ijat_Smart_Ulangkaji_AI.png")
LENSA = ch("04_Ejen_LENSA_Rayyan_Video_Claude_AI.png")
LAMAN = ch("05_Ejen_LAMAN_Sofea_Pembangunan_Website.png")
PENTAS = ch("06_Ejen_PENTAS_Mira_Slaid_Pembentangan.png")
LOGO = Image.open(f"{A}/01_Logo/Logo_PAKAR.png").convert("RGBA")
POSTER = Image.open(f"{A}/03_Poster/00_Poster_Utama_PAKAR.jpg").convert("RGBA")
QR = POSTER.crop((1318, 1612, 1595, 1815))
MERCH = POSTER.crop((495, 1555, 905, 1845))
SIJIL = POSTER.crop((1160, 1335, 1305, 1485))
MISI = [(KONSOL, "KONSOL", "AI Game Builder", (40, 110, 255)),
        (PALET, "PALET", "Creative Visual", (255, 40, 160)),
        (MINDA, "MINDA", "Smart Ulangkaji AI", (120, 220, 40)),
        (LENSA, "LENSA", "Video Claude AI", (255, 140, 40)),
        (LAMAN, "LAMAN", "Website", (150, 30, 70)),
        (PENTAS, "PENTAS", "Slaid", (150, 80, 230))]

def bg(top, bottom):
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3)) + (255,))
    return im

def city(im, col=(0, 180, 255)):
    d = ImageDraw.Draw(im)
    random.seed(4)
    x = 0
    while x < W:
        w = random.randint(30, 70); h = random.randint(150, 420)
        d.rectangle([x, 620 - h, x + w, 620], fill=(14, 28, 60, 255), outline=col + (255,))
        for wy in range(620 - h + 12, 610, 22):
            for wx in range(x + 6, x + w - 6, 12):
                if random.random() < .35: d.rectangle([wx, wy, wx + 4, wy + 8], fill=col + (200,))
        x += w + random.randint(4, 14)
    d.rectangle([0, 620, W, H], fill=(10, 20, 45, 255))
    for i in range(-6, 8):
        d.line([(W / 2, 620), (W / 2 + i * 120, H)], fill=col + (120,), width=2)
    for y in (660, 720, 800, 900):
        d.line([(0, y), (W, y)], fill=col + (90,), width=2)

def put(im, c, cx, bottom, h):
    c = c.copy(); r = h / c.height; c = c.resize((int(c.width * r), h))
    im.alpha_composite(c, (int(cx - c.width / 2), int(bottom - h)))

def glow(im, box, col, rad=25):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse(box, fill=col + (160,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(rad)))

def silhouette(im, cx, bottom, h, suit=False, label="HAIKAL"):
    """Penanda tempat untuk Haikal (reka baharu)."""
    d = ImageDraw.Draw(im)
    s = h / 400
    head = (cx - 32 * s, bottom - h, cx + 32 * s, bottom - h + 70 * s)
    body = [(cx - 55 * s, bottom - h + 80 * s), (cx + 55 * s, bottom - h + 80 * s),
            (cx + 45 * s, bottom - 150 * s), (cx - 45 * s, bottom - 150 * s)]
    fill = (40, 44, 55, 255) if suit else (90, 110, 140, 255)
    d.ellipse(head, fill=fill, outline=(255, 255, 255, 255), width=2)
    d.polygon(body, fill=fill, outline=(255, 255, 255, 255))
    d.rectangle([cx - 40 * s, bottom - 150 * s, cx - 8 * s, bottom], fill=fill, outline=(255, 255, 255, 255))
    d.rectangle([cx + 8 * s, bottom - 150 * s, cx + 40 * s, bottom], fill=fill, outline=(255, 255, 255, 255))
    if suit:
        for i, c in enumerate([(240, 40, 80), (0, 180, 255), (140, 230, 30), (255, 200, 0)]):
            x0 = cx - 34 * s + i * 18 * s
            d.polygon([(x0, bottom - h + 120 * s), (x0 + 14 * s, bottom - h + 120 * s),
                       (x0 + 8 * s, bottom - h + 136 * s), (x0 - 6 * s, bottom - h + 136 * s)], fill=c + (255,))
    d.text((cx, bottom + 14), label, font=F(15), fill=(255, 255, 255), anchor="mm")

def caption(im, text, y=780, size=30, col=(255, 255, 255)):
    d = ImageDraw.Draw(im)
    lines = textwrap.wrap(text, 22)
    hh = len(lines) * (size + 8) + 20
    d.rounded_rectangle([30, y - 10, W - 30, y - 10 + hh], 14, fill=(0, 0, 0, 170))
    for i, l in enumerate(lines):
        d.text((W / 2, y + 8 + i * (size + 8) + size / 2), l, font=F(size), fill=col, anchor="mm")

def logo(im, w, xy):
    l = LOGO.copy(); l.thumbnail((w, w)); im.alpha_composite(l, xy if xy else ((W - l.width) // 2, 30))

def phone(d, box, screen=(20, 20, 30)):
    d.rounded_rectangle(box, 22, fill=(15, 15, 20, 255), outline=(200, 200, 210, 255), width=4)
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 + 12, y0 + 30, x1 - 12, y1 - 30], 10, fill=screen + (255,))

