"""Storyboard 12 babak: versi aksi 'Serangan Virus BOSAN' (9:16).
Guna: python3 storyboard_aksi.py <folder_aset> <folder_output>"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sb_common.py")).read())

GREY = (120, 110, 140)
LOGO4 = [(240, 40, 80), (0, 180, 255), (140, 230, 30), (255, 200, 0)]

def smoke(im, box, n=40, col=(130, 110, 160), seed=1, a=90):
    random.seed(seed)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    x0, y0, x1, y1 = box
    for _ in range(n):
        r = random.randint(30, 90); x = random.randint(x0, x1); y = random.randint(y0, y1)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col + (a,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))

def bosan(im, cx, cy, s=1.0):
    """Wajah gergasi Virus BOSAN (penanda reka bentuk)."""
    smoke(im, (int(cx - 220 * s), int(cy - 160 * s), int(cx + 220 * s), int(cy + 160 * s)), 60, (110, 90, 150), 7, 140)
    d = ImageDraw.Draw(im)
    for ex in (-80, 80):
        x, y, r = cx + ex * s, cy - 30 * s, 40 * s
        d.ellipse([x - r, y - r, x + r, y + r], fill=(20, 15, 30, 255))
        for k in range(8):
            a = k * math.pi / 4
            c = int(80 + k * 20)
            d.ellipse([x + math.cos(a) * r * .6 - 6 * s, y + math.sin(a) * r * .6 - 6 * s,
                       x + math.cos(a) * r * .6 + 6 * s, y + math.sin(a) * r * .6 + 6 * s], fill=(c, c, c + 30, 255))
    d.arc([cx - 90 * s, cy + 20 * s, cx + 90 * s, cy + 110 * s], 200, 340, fill=(20, 15, 30, 255), width=int(10 * s))
    random.seed(3)
    for _ in range(14):
        y = cy + random.randint(int(-150 * s), int(150 * s))
        x = cx + random.randint(int(-200 * s), int(120 * s))
        d.rectangle([x, y, x + random.randint(30, 90) * s, y + 5 * s], fill=random.choice([(200, 60, 200), (90, 220, 255), (160, 160, 170)]) + (200,))

def zombie(im, cx, bottom, h):
    silhouette(im, cx, bottom, h, label="")
    d = ImageDraw.Draw(im); s = h / 400
    d.rectangle([cx - 14 * s, bottom - h + 110 * s, cx + 14 * s, bottom - h + 140 * s], fill=(200, 220, 255, 255))
    glow(im, (cx - 40 * s, bottom - h - 10 * s, cx + 40 * s, bottom - h + 90 * s), (150, 140, 170), 10)

def ruins(im):
    d = ImageDraw.Draw(im)
    random.seed(9)
    for x in range(0, W, 60):
        h = random.randint(120, 380)
        d.polygon([(x, 640), (x + 10, 640 - h), (x + 45, 640 - h + random.randint(10, 60)), (x + 60, 640)], fill=(25, 22, 35, 255))
    d.rectangle([0, 640, W, H], fill=(30, 26, 40, 255))
    for _ in range(18):
        x = random.randint(0, W); y = random.randint(650, 940)
        d.polygon([(x, y), (x + 40, y - 10), (x + 55, y + 15), (x + 10, y + 20)], fill=(55, 50, 65, 255))

def bolt(d, pts, col, w=5):
    d.line(pts, fill=col + (255,), width=w)

def zigzag(x0, y0, x1, y1, n=7, amp=25, seed=0):
    random.seed(seed)
    return [(x0 + (x1 - x0) * i / n + (random.randint(-amp, amp) if 0 < i < n else 0), y0 + (y1 - y0) * i / n) for i in range(n + 1)]

def visor(d, cx, cy, s=1.0, cracked=True):
    d.rounded_rectangle([cx - 70 * s, cy - 18 * s, cx + 70 * s, cy + 18 * s], 12, fill=(120, 220, 255, 200), outline=(230, 250, 255, 255), width=3)
    if cracked:
        d.line([(cx - 10 * s, cy - 18 * s), (cx + 5 * s, cy), (cx - 5 * s, cy + 18 * s)], fill="white", width=3)
        d.line([(cx + 5 * s, cy), (cx + 30 * s, cy - 10 * s)], fill="white", width=2)

# ---------- babak ----------
def a1():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
    glow(im, (170, 330, 370, 640), (80, 120, 255), 50)
    phone(d, (200, 340, 340, 620), (30, 40, 70))
    for i in range(5):
        d.rounded_rectangle([215, 380 + i * 44, 325, 414 + i * 44], 6, fill=(230, 230, 240, 255))
        d.ellipse([220, 388 + i * 44, 236, 404 + i * 44], fill=random.choice(LOGO4) + (255,))
    d.text((W / 2, 150), "5 DISEMBER 2026", font=F(34), fill="white", anchor="mm")
    d.text((W / 2, 195), "HARI PERTAMA CUTI", font=F(24, False), fill=(200, 200, 210), anchor="mm")
    d.text((W / 2, 760), "♥  dup-dup … ping! ping! ping!", font=F(20, False), fill=(170, 170, 180), anchor="mm")
    return im

def a2():
    im = bg((15, 10, 35), (40, 30, 70)); city(im, (150, 120, 200))
    smoke(im, (0, 150, W, 600), 70, (120, 100, 150), 2, 110)
    for i, x in enumerate((90, 200, 330, 450)):
        zombie(im, x, 880 - (i % 2) * 40, 240 - (i % 2) * 30)
    caption(im, "“Ia bermula… dengan satu skrol.”", 60, 26, (200, 190, 230))
    return im

def a3():
    im = bg((60, 0, 10), (20, 0, 10)); d = ImageDraw.Draw(im)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(255, 0, 0, 40), width=2)
    glow(im, (120, 200, 420, 700), (255, 30, 30), 60)
    put(im, PIXEL, 270, 860, 680)
    d.rounded_rectangle([60, 60, 480, 140], 10, fill=(255, 30, 30, 255))
    d.text((W / 2, 100), "⚠ AMARAN: VIRUS BOSAN", font=F(28), fill="white", anchor="mm")
    caption(im, "“Virus BOSAN. Seluruh bandar.”", 880, 24)
    return im

def a4():
    im = bg((20, 10, 40), (60, 40, 90)); city(im, (150, 120, 200))
    smoke(im, (0, 200, W, 620), 60, (130, 100, 160), 5, 120)
    d = ImageDraw.Draw(im); d.rectangle([0, 700, W, H], fill=(18, 18, 28, 255))
    chars = [KONSOL, PALET, MINDA, PIXEL, LENSA, LAMAN, PENTAS]
    for i, c in enumerate(chars):
        bk = c.copy().convert("RGBA")
        sil = Image.new("RGBA", bk.size, (25, 28, 45, 255)); sil.putalpha(bk.split()[3])
        put(im, sil, 50 + i * 74, 860, 300 if c is not PIXEL else 340)
    caption(im, "“Skuad P.A.K.A.R… gerak!”", 60, 28, (0, 220, 255))
    return im

def a5():
    im = bg((10, 10, 30), (30, 20, 60)); d = ImageDraw.Draw(im)
    labels = ["GAME", "VISUAL", "ULANGKAJI", "VIDEO", "WEBSITE", "SLAID"]
    for i, (c, code, mod, col) in enumerate(MISI):
        cx = 140 + (i % 2) * 260; top = 20 + (i // 2) * 310
        glow(im, (cx - 110, top + 20, cx + 110, top + 270), col, 30)
        d.rounded_rectangle([cx - 120, top, cx + 120, top + 295], 10, outline=col + (255,), width=3)
        put(im, c, cx, top + 255, 240)
        d.rectangle([cx - 120, top + 258, cx + 120, top + 295], fill=(0, 0, 0, 220))
        d.text((cx, top + 276), f"{code} • {labels[i]}", font=F(19), fill=col if sum(col) > 300 else (230, 200, 255), anchor="mm")
    return im

def a6():
    im = bg((25, 20, 35), (50, 40, 60)); ruins(im)
    bosan(im, 270, 260, 1.05)
    d = ImageDraw.Draw(im)
    for i, (c, *_ ) in enumerate(MISI[:3]):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); put(lay, c, 270, 900, 200)
        lay = lay.rotate(80, center=(270, 800)); im.alpha_composite(lay, (-170 + i * 170, -60))
    visor(d, 300, 720, 0.9)
    d.text((300, 760), "visor PIXEL retak", font=F(15, False), fill=(200, 200, 210), anchor="mm")
    caption(im, "“Mereka akan skrol… selama-lamanya.”", 830, 24, (255, 214, 0))
    return im

def a7():
    im = bg((15, 15, 25), (35, 30, 45)); ruins(im)
    for x in (70, 470): zombie(im, x, 800, 200)
    silhouette(im, 270, 820, 330, label="HAIKAL (tidak dijangkiti)")
    d = ImageDraw.Draw(im)
    phone(d, (330, 600, 380, 690), (10, 10, 10)); d.text((355, 645), "0%", font=F(14), fill=(255, 60, 60), anchor="mm")
    glow(im, (120, 860, 220, 920), (120, 220, 255), 15); visor(d, 170, 890, 0.5)
    caption(im, "“Kenapa… aku tak kena?”", 60, 26)
    return im

def a8():
    im = bg((5, 5, 15), (30, 20, 50)); ruins(im)
    glow(im, (120, 200, 420, 860), (255, 255, 255), 60)
    d = ImageDraw.Draw(im)
    for i, c in enumerate(LOGO4):
        bolt(d, zigzag(270, 60, 120 + i * 100, 860, 8, 40, i), c, 6)
    silhouette(im, 270, 820, 420, suit=True, label="HAIKAL → EJEN PERINTIS")
    visor(d, 270, 452, 0.5, cracked=False)
    caption(im, "“Tak perlu jadi pakar… untuk mula.”", 870, 22, (0, 220, 255))
    return im

def a9():
    im = bg((20, 15, 35), (45, 30, 60)); d = ImageDraw.Draw(im)
    bosan(im, 270, 220, 0.8)
    for i, (c, code, mod, col) in enumerate(MISI):
        a = i * math.pi / 3
        x, y = 270 + math.cos(a) * 120, 640 + math.sin(a) * 60
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=col + (255,), outline="white", width=2)
    glow(im, (210, 580, 330, 700), (255, 255, 255), 25)
    silhouette(im, 270, 900, 260, suit=True, label="")
    caption(im, "“Cuti ni… aku CIPTA!”", 410, 32, (255, 255, 255))
    return im

def a10():
    im = bg((40, 60, 120), (255, 190, 120)); d = ImageDraw.Draw(im)
    glow(im, (60, 40, 480, 480), (255, 255, 230), 70)
    random.seed(11)
    for _ in range(120):
        x, y = random.randint(0, W), random.randint(0, 500); c = random.choice(LOGO4 + [(150, 130, 180)])
        d.rectangle([x, y, x + 10, y + 10], fill=c + (255,))
    d.rectangle([0, 700, W, H], fill=(60, 60, 90, 255))
    for i, x in enumerate((60, 140, 400, 480)):
        silhouette(im, x, 930, 220 + (i % 2) * 40, label="")
    put(im, MINDA, 200, 760, 230); put(im, PALET, 340, 760, 230)
    silhouette(im, 270, 900, 300, suit=True, label="")
    caption(im, "BOSAN pecah · remaja terjaga · sorakan", 560, 22)
    return im

def a11():
    im = bg((10, 10, 30), (30, 30, 80)); city(im, (255, 214, 0))
    order = [PALET, KONSOL, MINDA, None, LENSA, LAMAN, PENTAS]
    for i, c in enumerate(order):
        x = 45 + i * 75
        if c is None: continue
        put(im, c, x, 760, 300)
    put(im, PIXEL, 150, 860, 420)
    glow(im, (300, 470, 470, 860), (255, 255, 255), 30)
    silhouette(im, 390, 840, 360, suit=True, label="EJEN PERINTIS")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 40, 500, 150], 14, fill=(0, 0, 0, 190))
    d.text((W / 2, 75), "SKUAD P.A.K.A.R", font=F(36), fill=(255, 214, 0), anchor="mm")
    d.text((W / 2, 120), "PERLUKAN ANDA", font=F(30), fill="white", anchor="mm")
    return im

def a12():
    im = s10_card()
    return im

def s10_card():
    im = bg((8, 18, 50), (30, 20, 90)); d = ImageDraw.Draw(im)
    logo(im, 400, None)
    d.text((W / 2, 205), "5–31 DISEMBER 2026", font=F(34), fill=(255, 214, 0), anchor="mm")
    d.text((W / 2, 245), "6 MISI · SERENDAH RM39 · FIZIKAL & ONLINE", font=F(19), fill="white", anchor="mm")
    d.rounded_rectangle([130, 280, 410, 560], 18, fill="white")
    q = QR.resize((254, 254)); im.alpha_composite(q, (143, 293))
    d.text((W / 2, 590), "Imbas QR · Sertai misi", font=F(22, False), fill="white", anchor="mm")
    d.rounded_rectangle([70, 630, 470, 770], 16, fill=(255, 214, 0, 255))
    d.text((W / 2, 660), "HELPDESK P.A.K.A.R", font=F(20), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 698), "012-860 9211", font=F(32), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 740), "011-2851 1241", font=F(32), fill=(15, 25, 80), anchor="mm")
    d.text((W / 2, 820), "www.kagumgroup.com", font=F(24), fill="white", anchor="mm")
    return im

SCENES = [
 (1, "0:00–0:03", "ATTENTION", a1, "Skrin hitam; satu telefon menyala, notifikasi bertimbun.", "SFX: degupan jantung, ping notifikasi makin laju.", "Statik, perlahan push-in."),
 (2, "0:03–0:07", "ATTENTION", a2, "Bandar neon dijangkiti asap kelabu-ungu; remaja kaku skrol.", "VO: “Ia bermula… dengan satu skrol.”", "Syot udara, drone turun."),
 (3, "0:07–0:10", "ATTENTION", a3, "Markas, lampu amaran merah. PIXEL berpaling.", "Siren. PIXEL: “Virus BOSAN. Seluruh bandar.”", "Close-up, whip ke wajah."),
 (4, "0:10–0:13", "INTEREST", a4, "Syot belakang: tujuh ejen di bumbung menghadap bandar.", "Muzik epik. PIXEL: “Skuad P.A.K.A.R… gerak!”", "Crane naik perlahan (rujukan 2)."),
 (5, "0:13–0:21", "INTEREST", a5, "Montaj kuasa enam ejen dengan kad nama.", "SFX kuasa ikut rentak dram.", "Potongan 1.3 s (rujukan 2 & 5)."),
 (6, "0:21–0:26", "INTEREST", a6, "BOSAN jadi wajah gergasi; ejen tumbang; visor PIXEL retak.", "BOSAN: “Cuti ini milik aku…” Muzik berhenti.", "Gerak perlahan pada visor jatuh."),
 (7, "0:26–0:30", "DESIRE", a7, "Haikal tidak dijangkiti; telefon mati 0%; nampak visor.", "Telefon mati. HAIKAL: “Kenapa… aku tak kena?”", "Kad hitam, kemudian rack focus ke visor."),
 (8, "0:30–0:36", "DESIRE", a8, "Haikal pakai visor; kilat empat warna; sut terbentuk.", "PIXEL (lemah): “Tak perlu jadi pakar… untuk mula.”", "Satu syot panjang, slow-mo (rujukan 3)."),
 (9, "0:36–0:42", "DESIRE", a9, "Haikal vs BOSAN; enam simbol misi bercantum.", "BOSAN: “Kau cuma budak biasa.” HAIKAL: “Cuti ni… aku CIPTA!”", "Shot-reverse-shot 2 s (rujukan 4)."),
 (10, "0:42–0:48", "DESIRE", a10, "BOSAN pecah jadi piksel; remaja terjaga; ibu bapa peluk anak.", "Letupan cahaya, sorakan.", "Wide shot, orang ramai (rujukan 6)."),
 (11, "0:48–0:53", "ACTION", a11, "Lapan ejen berjalan ke kamera; lencana PERINTIS menyala.", "VO: “Jangan biar BOSAN menang. Skuad perlukan ejen baharu.”", "Hero walk, slow-mo."),
 (12, "0:53–1:00", "ACTION", a12, "Kad penutup: logo, tarikh, harga, QR, helpdesk.", "VO: “Imbas QR. Sertai misi sekarang.”", "Statik ≥ 4 s."),
]
PHASE = {"ATTENTION": (255, 70, 90), "INTEREST": (0, 190, 255), "DESIRE": (255, 160, 0), "ACTION": (120, 220, 40)}

panels = []
for n, t, ph, fn, vis, aud, cam in SCENES:
    p = fn().convert("RGB"); p.save(f"{OUT}/aksi_babak_{n:02d}.png")
    panels.append((n, t, ph, p, vis, aud, cam))

CW, PH_, NH, COLS = 360, 640, 280, 6
sheet = Image.new("RGB", (CW * COLS + 60, 170 + 2 * (PH_ + NH + 70)), (11, 20, 38))
d = ImageDraw.Draw(sheet)
l = LOGO.copy(); l.thumbnail((330, 120)); sheet.paste(l, (30, 25), l)
d.text((390, 55), "STORYBOARD AKSI — Serangan Virus BOSAN (60 s, 9:16)", font=F(44), fill=(255, 214, 0))
d.text((390, 110), "Struktur AIDA · Hero: Haikal → Ejen PERINTIS · Siluet/bentuk kelabu = watak belum direka", font=F(22, False), fill=(220, 220, 230))
for i, (n, t, ph, p, vis, aud, cam) in enumerate(panels):
    x = 30 + (i % COLS) * CW; y = 170 + (i // COLS) * (PH_ + NH + 70)
    col = PHASE[ph]
    d.rectangle([x + 6, y, x + CW - 6, y + 40], fill=col)
    d.text((x + 14, y + 20), f"BABAK {n}", font=F(19), fill=(10, 10, 20), anchor="lm")
    d.text((x + CW - 14, y + 20), f"{t} · {ph}", font=F(14), fill=(10, 10, 20), anchor="rm")
    sheet.paste(p.resize((CW - 12, PH_)), (x + 6, y + 44))
    ny = y + 44 + PH_ + 10
    for lbl, txt, c2 in (("VISUAL", vis, (255, 255, 255)), ("AUDIO", aud, (0, 220, 255)), ("KAMERA", cam, (255, 214, 0))):
        d.text((x + 10, ny), lbl, font=F(14), fill=c2); ny += 18
        for ln in textwrap.wrap(txt, 38):
            d.text((x + 10, ny), ln, font=F(14, False), fill=(225, 225, 235)); ny += 18
        ny += 6
sheet.save(f"{OUT}/Storyboard_Aksi_BOSAN_60s.png")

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
    dd.text((620, 1700), "Storyboard Aksi P.A.K.A.R — Serangan Virus BOSAN", font=F(20, False), fill=(120, 120, 130), anchor="mm")
    pages.append(pg)
pages[0].save(f"{OUT}/Storyboard_Aksi_BOSAN_60s.pdf", save_all=True, append_images=pages[1:], resolution=150)
print("ok")
