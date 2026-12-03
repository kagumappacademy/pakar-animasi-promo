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

# ---------- babak ----------
def s1():
    im = bg((10, 12, 30), (25, 30, 55)); d = ImageDraw.Draw(im)
    d.rectangle([300, 120, 500, 360], fill=(230, 230, 235, 255)); d.rectangle([300, 120, 500, 160], fill=(200, 40, 60, 255))
    d.text((400, 140), "DISEMBER", font=F(20), fill="white", anchor="mm")
    for r in range(5):
        for c in range(7): d.rectangle([310 + c * 27, 172 + r * 36, 330 + c * 27, 198 + r * 36], outline=(160, 160, 170, 255))
    d.rectangle([0, 620, W, 760], fill=(60, 70, 110, 255)); d.rectangle([0, 600, W, 625], fill=(200, 200, 220, 255))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    silhouette(lay, 270, 700, 260, label="")
    lay = lay.rotate(90, center=(270, 570))
    im.alpha_composite(lay, (-80, 30))
    ImageDraw.Draw(im).text((150, 655), "HAIKAL (berbaring)", font=F(15), fill="white", anchor="mm")
    phone(d, (330, 440, 430, 620), (40, 40, 60))
    d.text((380, 515), "3%", font=F(28), fill=(255, 60, 60), anchor="mm")
    d.rectangle([355, 545, 405, 565], outline=(255, 60, 60, 255), width=3); d.rectangle([357, 547, 362, 563], fill=(255, 60, 60, 255))
    caption(im, "Cuti sebulan. Nak buat apa?")
    return im

def s2():
    im = bg((5, 5, 20), (40, 0, 60)); d = ImageDraw.Draw(im)
    glow(im, (60, 150, 480, 700), (0, 180, 255), 50)
    phone(d, (120, 300, 420, 820), (0, 30, 60))
    random.seed(2)
    for _ in range(25):
        y = random.randint(340, 780); d.rectangle([132, y, 408, y + random.randint(3, 12)], fill=random.choice([(255, 40, 160), (0, 220, 255)]) + (255,))
    put(im, PIXEL, 260, 760, 560)
    caption(im, "“Kau nak cipta apa?”", 840, 30, (0, 230, 255))
    return im

def s3():
    im = bg((5, 15, 50), (20, 40, 110)); city(im)
    logo(im, 420, None)
    for i, (c, *_ ) in enumerate(MISI):
        x = 60 + i * 84; put(im, c, x, 640, 250)
    glow(im, (170, 380, 370, 760), (0, 200, 255), 40)
    put(im, PIXEL, 270, 760, 440)
    silhouette(im, 470, 790, 150, label="HAIKAL")
    caption(im, "Selamat datang ke Markas P.A.K.A.R, rekrut!", 825, 22, (255, 214, 0))
    return im

def s4():
    im = bg((5, 15, 50), (15, 25, 70)); d = ImageDraw.Draw(im)
    d.text((W / 2, 50), "6 PINTU MISI", font=F(34), fill=(255, 214, 0), anchor="mm")
    for i, (c, code, mod, col) in enumerate(MISI):
        cx = 140 + (i % 2) * 260; top = 95 + (i // 2) * 285
        d.rounded_rectangle([cx - 115, top, cx + 115, top + 265], 14, fill=(10, 20, 45, 255), outline=col + (255,), width=4)
        put(im, c, cx, top + 215, 200)
        d.text((cx, top + 232), f"Ejen {code}", font=F(20), fill=col if sum(col) > 300 else (230, 230, 255), anchor="mm")
        d.text((cx, top + 253), f"0{i+1} {mod}", font=F(14, False), fill="white", anchor="mm")
    return im

def s5():
    im = bg((25, 10, 40), (60, 20, 70)); city(im, (255, 60, 170))
    silhouette(im, 150, 740, 330, label="HAIKAL (garu kepala)")
    d = ImageDraw.Draw(im); d.text((150, 330), "?", font=F(80), fill=(255, 214, 0), anchor="mm")
    put(im, PALET, 380, 770, 520)
    caption(im, "Mesra pemula · Tiada pengalaman AI", 800, 26)
    return im

def s6():
    im = bg((5, 15, 50), (10, 30, 80)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 140, 480, 420], 12, fill=(30, 30, 40, 255), outline=(180, 180, 190, 255), width=4)
    d.rectangle([75, 155, 465, 405], fill=(120, 200, 255, 255))
    d.rectangle([75, 360, 465, 405], fill=(60, 170, 60, 255))
    for x, y in ((150, 320), (270, 280), (380, 240)): d.rectangle([x, y, x + 70, y + 18], fill=(140, 90, 40, 255))
    d.ellipse([300, 210, 330, 240], fill=(255, 210, 0, 255))
    silhouette(im, 195, 318, 70, label="")
    d.polygon([(30, 420), (510, 420), (540, 450), (0, 450)], fill=(160, 160, 170, 255))
    silhouette(im, 150, 790, 280, label="HAIKAL")
    put(im, KONSOL, 400, 800, 360)
    caption(im, "“Eh… ni game aku?!”", 830, 30, (255, 214, 0))
    return im

def s7():
    im = bg((40, 30, 50), (90, 60, 70)); d = ImageDraw.Draw(im)
    for i, (lbl, col) in enumerate((("POSTER", (255, 40, 160)), ("VIDEO", (255, 140, 40)), ("WEBSITE", (150, 30, 70)))):
        x = 30 + i * 165
        d.rounded_rectangle([x, 40, x + 150, 230], 10, fill=col + (255,), outline="white", width=3)
        d.text((x + 75, 135), lbl, font=F(20), fill="white", anchor="mm")
    d.text((W / 2, 260), "↓ potong ke rumah", font=F(18, False), fill=(230, 230, 230), anchor="mm")
    d.rectangle([0, 300, W, 740], fill=(110, 80, 60, 255)); d.rectangle([0, 620, W, 740], fill=(80, 55, 40, 255))
    silhouette(im, 170, 680, 300, label="HAIKAL")
    silhouette(im, 390, 680, 340, label="IBU (reka baharu)")
    d.rounded_rectangle([200, 470, 330, 560], 8, fill=(40, 40, 50, 255), outline="white", width=2)
    caption(im, "“Kamu buat sendiri?”", 790, 30)
    return im

def s8():
    im = bg((5, 15, 50), (30, 20, 90)); d = ImageDraw.Draw(im)
    glow(im, (40, 80, 500, 600), (0, 150, 255), 60)
    s = SIJIL.resize((200, 207)); im.alpha_composite(s, (40, 110))
    m = MERCH.resize((300, 212)); im.alpha_composite(m, (220, 90))
    d.rounded_rectangle([90, 380, 450, 560], 26, fill=(255, 214, 0, 255), outline="white", width=5)
    d.text((W / 2, 420), "HARGA SERENDAH", font=F(24), fill=(200, 20, 40), anchor="mm")
    d.text((W / 2, 495), "RM39", font=F(92), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 610), "Fizikal & Online", font=F(28), fill="white", anchor="mm")
    caption(im, "Diskaun kombo sehingga 15% · Merchandise peserta fizikal", 680, 22)
    return im

def s9():
    im = bg((5, 15, 50), (20, 40, 110)); city(im, (255, 214, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 40, 480, 120], 14, fill=(10, 20, 45, 230), outline=(255, 214, 0, 255), width=3)
    d.text((W / 2, 80), "5–31 DISEMBER 2026", font=F(34), fill=(255, 214, 0), anchor="mm")
    for i, (c, *_ ) in enumerate(MISI):
        x = 45 + i * 90; put(im, c, x, 700, 270)
    put(im, PIXEL, 160, 820, 420)
    glow(im, (300, 420, 480, 820), (255, 255, 255), 35)
    silhouette(im, 390, 800, 320, suit=True, label="EJEN PERINTIS")
    caption(im, "Siapa lagi nak sertai skuad?", 850, 26)
    return im

def s10():
    im = bg((8, 18, 50), (30, 20, 90)); d = ImageDraw.Draw(im)
    logo(im, 440, None)
    d.text((W / 2, 230), "DAFTAR SEKARANG", font=F(38), fill=(255, 214, 0), anchor="mm")
    d.rounded_rectangle([110, 270, 430, 590], 18, fill="white")
    q = QR.resize((290, 290)); im.alpha_composite(q, (125, 285))
    d.text((W / 2, 620), "Imbas QR untuk mendaftar", font=F(22, False), fill="white", anchor="mm")
    d.rounded_rectangle([70, 660, 470, 800], 16, fill=(255, 214, 0, 255))
    d.text((W / 2, 690), "HELPDESK P.A.K.A.R", font=F(20), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 728), "012-860 9211", font=F(32), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 770), "011-2851 1241", font=F(32), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 850), "www.kagumgroup.com", font=F(24), fill="white", anchor="mm")
    d.text((W / 2, 900), "Dibina untuk generasi pencipta.", font=F(20, False), fill=(0, 220, 255), anchor="mm")
    return im

SCENES = [
 (1, "0:00–0:03", "ATTENTION", s1, "Bilik malap. Haikal terbaring, telefon 3%. Kalendar Disember kosong.", "SFX: jam berdetik, kipas. HAIKAL: “Cuti sebulan… nak buat apa ni?”", "Zoom perlahan ke telefon."),
 (2, "0:03–0:08", "ATTENTION", s2, "Skrin glitch. Tangan Ejen PIXEL keluar dari telefon dan menarik Haikal masuk.", "SFX: glitch, whoosh. PIXEL: “Cuti kali ini… kau nak cipta apa?”", "Whip-pan masuk ke dalam skrin."),
 (3, "0:08–0:12", "INTEREST", s3, "Haikal mendarat di Markas P.A.K.A.R. PIXEL di tengah, enam ejen misi di belakang.", "Muzik upbeat masuk. PIXEL: “Selamat datang ke Markas P.A.K.A.R, rekrut!”", "Kamera naik dari kaki ke logo (tilt up)."),
 (4, "0:12–0:21", "INTEREST", s4, "Enam pintu misi terbuka, 1.5 s setiap satu; demo kemahiran setiap ejen.", "Setiap ejen sebut kod: “Ejen KONSOL, bina game! … Ejen PENTAS, bentang slaid!”", "Potongan ikut rentak; satu pintu satu beat."),
 (5, "0:21–0:24", "INTEREST", s5, "Haikal garu kepala. Ejen PALET kenyit mata.", "HAIKAL: “Tapi aku tak reti AI…” PALET: “Tak perlu pengalaman. Kita mula dari asas!”", "Two-shot, kamera statik."),
 (6, "0:24–0:31", "DESIRE", s6, "Haikal di laptop bersama Ejen KONSOL; watak game mirip dirinya melompat.", "SFX: bunyi coin. HAIKAL: “Eh… ni game aku?!”", "Push-in ke skrin laptop."),
 (7, "0:31–0:38", "DESIRE", s7, "Montaj hasil Haikal; potong ke rumah, Ibu melihat dan senyum bangga.", "IBU: “Kamu buat sendiri?” Haikal angguk.", "Montaj 3 kad pantas, kemudian babak hangat."),
 (8, "0:38–0:46", "DESIRE", s8, "Sijil, baju P.A.K.A.R dan tanda harga terbang masuk.", "VO: “Sijil disediakan. Fizikal dan online. Harga serendah RM39…”", "Elemen masuk satu demi satu dengan pop."),
 (9, "0:46–0:53", "ACTION", s9, "Haikal kini Ejen PERINTIS (sut berjalur empat warna). Skuad tunjuk ke kamera.", "PIXEL: “Ejen Perintis, misi pertama kau bermula! Siapa lagi nak sertai skuad?”", "Kilatan cahaya transformasi; hero pose."),
 (10, "0:53–1:00", "ACTION", s10, "Kad penutup: QR, helpdesk, laman web, logo.", "VO: “Imbas QR atau WhatsApp kami sekarang. P.A.K.A.R — dibina untuk generasi pencipta.”", "Statik ≥ 4 s supaya QR boleh diimbas."),
]
PHASE = {"ATTENTION": (255, 70, 90), "INTEREST": (0, 190, 255), "DESIRE": (255, 160, 0), "ACTION": (120, 220, 40)}

panels = []
for n, t, ph, fn, vis, aud, cam in SCENES:
    p = fn().convert("RGB")
    p.save(f"{OUT}/babak_{n:02d}.png")
    panels.append((n, t, ph, p, vis, aud, cam))

# helaian storyboard: 5 x 2, setiap sel = panel + nota
CW, PH_, NH = 400, 711, 300
sheet = Image.new("RGB", (CW * 5 + 60, 170 + 2 * (PH_ + NH + 70)), (11, 20, 38))
d = ImageDraw.Draw(sheet)
l = LOGO.copy(); l.thumbnail((330, 120)); sheet.paste(l, (30, 25), l)
d.text((390, 60), "STORYBOARD — Animasi Promosi P.A.K.A.R (60 s, 9:16)", font=F(44), fill=(255, 214, 0))
d.text((390, 115), "Struktur AIDA · Skuad Ejen P.A.K.A.R · Siluet = Haikal / Ibu (watak reka baharu)", font=F(24, False), fill=(220, 220, 230))
for i, (n, t, ph, p, vis, aud, cam) in enumerate(panels):
    x = 30 + (i % 5) * CW; y = 170 + (i // 5) * (PH_ + NH + 70)
    col = PHASE[ph]
    d.rectangle([x + 8, y, x + CW - 8, y + 44], fill=col)
    d.text((x + 18, y + 22), f"BABAK {n}", font=F(22), fill=(10, 10, 20), anchor="lm")
    d.text((x + CW - 18, y + 22), f"{t} · {ph}", font=F(17), fill=(10, 10, 20), anchor="rm")
    sheet.paste(p.resize((CW - 16, PH_)), (x + 8, y + 48))
    ny = y + 48 + PH_ + 10
    for lbl, txt, c2 in (("VISUAL", vis, (255, 255, 255)), ("AUDIO", aud, (0, 220, 255)), ("KAMERA", cam, (255, 214, 0))):
        d.text((x + 12, ny), lbl, font=F(15), fill=c2); ny += 20
        for ln in textwrap.wrap(txt, 40):
            d.text((x + 12, ny), ln, font=F(15, False), fill=(225, 225, 235)); ny += 19
        ny += 8
sheet.save(f"{OUT}/Storyboard_PAKAR_60s.png")

# PDF: satu halaman satu babak
pages = []
for n, t, ph, p, vis, aud, cam in panels:
    pg = Image.new("RGB", (1240, 1754), "white"); dd = ImageDraw.Draw(pg)
    dd.rectangle([0, 0, 1240, 110], fill=(11, 20, 38))
    dd.text((50, 55), f"BABAK {n}  ·  {t}", font=F(44), fill="white", anchor="lm")
    dd.text((1190, 55), ph, font=F(40), fill=PHASE[ph], anchor="rm")
    pg.paste(p.resize((720, 1280)), (50, 160))
    ny = 170
    for lbl, txt in (("VISUAL", vis), ("AUDIO / DIALOG", aud), ("KAMERA", cam)):
        dd.text((800, ny), lbl, font=F(26), fill=(11, 20, 38)); ny += 40
        for ln in textwrap.wrap(txt, 26):
            dd.text((800, ny), ln, font=F(24, False), fill=(40, 40, 50)); ny += 34
        ny += 30
    dd.text((620, 1700), "Storyboard P.A.K.A.R — Kagum Academy", font=F(20, False), fill=(120, 120, 130), anchor="mm")
    pages.append(pg)
pages[0].save(f"{OUT}/Storyboard_PAKAR_60s.pdf", save_all=True, append_images=pages[1:], resolution=150)
print("ok")
