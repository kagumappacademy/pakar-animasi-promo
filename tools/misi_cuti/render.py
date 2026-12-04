"""Render video MISI CUTI (3 episod × 45 s, 1080×1920, 30 fps).

Guna:  python3 tools/misi_cuti/render.py [1 2 3] [--preview]
Input:  storyboard/MISI_CUTI/**/Pxx_*.png, audio/vo/*.mp3, 01_Logo/Logo_PAKAR.png
Output: video/MISI_CUTI_EP1.mp4 ... EP3.mp4
"""
import glob
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(__file__))
import audio as A  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W, H, FPS, DUR = 1080, 1920, 30, 45.0
OVER = 1.3  # imej sumber dibesarkan untuk ruang zoom/pan
F_SUB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
F_TITLE = "/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf"
F_SMALL = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
if not os.path.exists(F_SUB):  # Windows: Inter tiada, guna Segoe UI
    _WF = os.path.join(os.environ.get("WINDIR", "C:/Windows"), "Fonts")
    F_SUB = os.path.join(_WF, "seguibl.ttf")
    F_TITLE = os.path.join(_WF, "seguibli.ttf")
    F_SMALL = os.path.join(_WF, "segoeuib.ttf")
WHITE, YELLOW, CYAN = (255, 255, 255), (255, 214, 0), (0, 229, 255)
LOGO_STRIPE = [(235, 51, 51), (40, 120, 255), (60, 200, 80), (255, 205, 0)]


def panel(n):
    return glob.glob(os.path.join(ROOT, "storyboard/MISI_CUTI/*/P%02d_*.png" % n))[0]


def flow_clip(n):
    p = os.path.join(ROOT, "storyboard/MISI_CUTI/klip_flow/P%02d.mp4" % n)
    return p if os.path.exists(p) else None


class ClipReader:
    """Baca klip Flow bingkai demi bingkai (30 fps, 1080×1920). Audio klip diabaikan."""

    def __init__(self, path):
        self.path, self.proc, self.n, self.last = path, None, -1, None

    def frame(self, tl):
        if self.proc is None:
            self.proc = subprocess.Popen(
                ["ffmpeg", "-v", "error", "-i", self.path, "-an",
                 "-vf", "fps=%d,scale=%d:%d:flags=lanczos" % (FPS, W, H),
                 "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        idx = max(0, int(tl * FPS))
        size = W * H * 3
        while self.n < idx:
            buf = self.proc.stdout.read(size)
            if len(buf) < size:
                break  # klip habis: kekalkan bingkai terakhir
            self.last = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
            self.n += 1
        return self.last.astype(np.float32)

    def close(self):
        if self.proc:
            self.proc.stdout.close()
            self.proc.wait()


def clip_shake(fr, shake, rnd):
    z = 1.04
    cw, ch = int(W / z), int(H / z)
    x0 = int((W - cw) / 2 + rnd.uniform(-1, 1) * shake * W * 0.012)
    y0 = int((H - ch) / 2 + rnd.uniform(-1, 1) * shake * H * 0.008)
    x0, y0 = int(np.clip(x0, 0, W - cw)), int(np.clip(y0, 0, H - ch))
    crop = Image.fromarray(fr[y0:y0 + ch, x0:x0 + cw].astype(np.uint8))
    return np.asarray(crop.resize((W, H), Image.BILINEAR)).astype(np.float32)


def vo(name, take="a"):
    return os.path.join(ROOT, "audio/vo/%s_%s.mp3" % (name, take))


# ---------------------------------------------------------------- timeline
# shot: (panel, mula, tamat, kamera(z0,z1,px0,py0,px1,py1), fx, transisi masuk)
# sub:  (mula, tamat, teks, warna)
# txt:  (mula, tamat, jenis, teks)
# vo:   (masa, fail, bosan?)
EPISODES = {
    1: dict(
        title=("EPISOD 1", "ISYARAT KELABU"),
        shots=[
            (1, 0, 4, (1.0, 1.12, 0, -0.4, 0, 0.3), {"vignette"}, "black"),
            (2, 4, 12, (1.05, 1.16, -0.3, 0, 0.2, 0), set(), "fade"),
            (3, 12, 15.5, (1.0, 1.25, 0, 0, 0, 0), {"glitch"}, "cut"),
            (4, 15.5, 21, (1.15, 1.02, 0, -0.5, 0, 0), {"alarm"}, "cut"),
            (5, 21, 28, (1.18, 1.02, 0, 0.3, 0, 0), set(), "fade"),
            (6, 28, 33, (1.0, 1.2, 0.3, 0, 0.5, -0.1), {"glitch_soft", "vignette"}, "black"),
            (7, 33, 38, (1.2, 1.05, 0.2, 0, -0.1, 0), {"shake", "flash_in"}, "cut"),
            (8, 38, 45, (1.0, 1.22, 0, 0.2, 0, 0.35), {"glitch", "vignette"}, "cut"),
        ],
        subs=[
            (4.3, 8.0, "Haikal, tidur. Esok dah cuti.", WHITE),
            (8.1, 12.0, "Cuti pun… nak buat apa?", WHITE),
            (16.3, 20.1, "Isyarat kelabu. Sumbernya… sebuah rumah.", WHITE),
            (25.5, 27.7, "Skuad… bersedia.", WHITE),
            (33.4, 35.4, "JANGAN SENTUH SKRIN TU!", WHITE),
            (39.3, 41.2, "Terlambat.", YELLOW),
        ],
        txt=[
            (0.3, 2.6, "title", None),
            (2.4, 4.0, "tag", "MALAM SEBELUM CUTI"),
            (16.0, 21.0, "alert", "AMARAN: ISYARAT TIDAK DIKENALI"),
            (21.3, 25.3, "names", ["KONSOL", "PALET", "MINDA", "LENSA", "LAMAN", "PENTAS"]),
            (42.0, 45.0, "bersambung", "EPISOD 2"),
        ],
        vo=[(4.3, "EP1_P02_ibu", False), (8.1, "EP1_P02_haikal", False), (16.3, "EP1_P04_pixel", False),
            (25.5, "EP1_P05_pixel", False), (33.4, "EP1_P07_pixel", False), (39.3, "EP1_P08_bosan", True)],
    ),
    2: dict(
        title=("EPISOD 2", "BANDAR SKROL"),
        shots=[
            (9, 0, 5, (1.12, 1.0, 0, 0, 0, 0), set(), "black"),
            (10, 5, 12, (1.0, 1.18, 0, 0.6, 0, -0.4), {"glitch_soft"}, "fade"),
            (11, 12, 17, (1.15, 1.03, -0.2, 0.3, 0.4, -0.2), set(), "cut"),
            (12, 17, 22.5, (1.2, 1.05, 0.3, 0.2, -0.2, 0), {"shake_soft"}, "cut"),
            (13, 22.5, 28, (1.05, 1.2, -0.4, 0, 0.4, 0), {"shake_soft"}, "cut"),
            (14, 28, 33.5, (1.2, 1.05, 0, -0.5, 0, 0.5), set(), "cut"),
            (15, 33.5, 39, (1.0, 1.15, 0, 0, 0, 0), {"shake", "flash_in", "desat"}, "cut"),
            (16, 39, 45, (1.0, 1.25, 0.4, -0.3, 0.2, -0.1), {"vignette", "glitch_soft"}, "black"),
        ],
        subs=[
            (1.6, 3.9, "Apa… benda tu?", WHITE),
            (5.6, 11.9, "Cuti ini milik aku. Mereka akan skrol… selama-lamanya.", YELLOW),
            (12.4, 15.5, "Berpecah! Kita selamatkan seorang demi seorang.", WHITE),
            (24.0, 26.8, "Kelemahan dia… KREATIVITI!", WHITE),
            (30.0, 32.7, "Diorang… cipta benda.", WHITE),
            (41.0, 42.8, "…Kau.", YELLOW),
        ],
        txt=[
            (0.3, 2.6, "title", None),
            (2.6, 4.8, "tag", "SEBELUM INI: ISYARAT KELABU"),
            (43.0, 45.0, "bersambung", "EPISOD 3"),
        ],
        vo=[(1.6, "EP2_P09_haikal", False), (5.6, "EP2_P10_bosan", True), (12.4, "EP2_P11_pixel", False),
            (24.0, "EP2_P13_minda", False), (30.0, "EP2_P14_haikal", False), (41.0, "EP2_P16_bosan", True)],
    ),
    3: dict(
        title=("EPISOD 3", "EJEN KELAPAN"),
        shots=[
            (17, 0, 5, (1.0, 1.12, 0, -0.2, 0, 0.3), {"vignette"}, "black"),
            (18, 5, 10, (1.05, 1.2, 0, 0, 0, 0.1), {"vignette"}, "fade"),
            (19, 10, 15.5, (1.2, 1.0, 0, 0.5, 0, 0), {"flash_in", "shake_soft"}, "cut"),
            (20, 15.5, 23, (1.0, 1.15, -0.3, 0.4, 0.2, -0.4), set(), "cut"),
            (21, 23, 28, (1.15, 1.0, 0.3, 0.2, 0, 0), {"golden"}, "cut"),
            (22, 28, 33, (1.0, 1.15, 0.3, -0.4, 0, 0), {"flash_in", "shake"}, "cut"),
            (23, 33, 38.5, (1.12, 1.0, 0, 0, 0, 0.2), set(), "fade"),
            (24, 38.5, 45, (1.08, 1.0, 0, 0.5, 0, 0.2), set(), "fade"),
        ],
        subs=[
            (2.0, 4.6, "Kenapa… aku tak kena?", WHITE),
            (6.0, 9.0, "Tak perlu jadi pakar… untuk mula.", WHITE),
            (16.0, 18.4, "Kau cuma budak biasa.", YELLOW),
            (18.6, 23.0, "Betul. Tapi aku dah tengok macam mana diorang cipta.", WHITE),
            (24.5, 27.4, "Cuti ni… aku CIPTA!", WHITE),
            (33.5, 35.0, "Haikal…", WHITE),
            (35.5, 38.2, "Selamat datang, Ejen PERINTIS.", WHITE),
        ],
        txt=[
            (0.3, 2.6, "title", None),
            (39.8, 45.0, "end", None),
        ],
        vo=[(2.0, "EP3_P17_haikal", False), (6.0, "EP3_P18_pixel", False), (16.0, "EP3_P20_bosan", True),
            (18.6, "EP3_P20_haikal", False), (24.5, "EP3_P21_haikal", False), (33.5, "EP3_P23_ibu", False),
            (35.5, "EP3_P23_pixel", False), (40.6, "EP3_P24_vo", False)],
    ),
}


# ---------------------------------------------------------------- audio
def build_audio(ep, cfg):
    m = A.Mix(DUR)
    am, ama = [110, 130.81, 164.81], [55, 65.4, 82.4]
    if ep == 1:
        m.add("music", 0, A.drone(28, 55, 0.16))
        for i, tt in enumerate(np.arange(0.2, 4, 0.45 - 0.0)):
            m.add("sfx", tt, A.ping(1500 + 120 * (i % 4), 0.18))
        for tt in np.arange(0, 4, 1.0):
            m.add("sfx", tt, A.heartbeat(1, 0.7))
        m.add("sfx", 12.0, A.glitch(0.8)); m.add("sfx", 13.8, A.glitch(0.5))
        m.add("music", 12, A.pad(am, 9, 0.05))
        m.add("sfx", 15.5, A.siren(5.5))
        m.add("music", 21, A.drums(7, 120, 0.35)); m.add("music", 21, A.ostinato(7))
        for i in range(6):
            m.add("sfx", 21.3 + 0.67 * i, A.power_zap(330 * (1.12 ** i), 0.5, 0.18))
        for tt in np.arange(28, 33, 1.1):
            m.add("sfx", tt, A.heartbeat(1, 0.5))
        m.add("sfx", 29.0, A.breath()); m.add("sfx", 30.6, A.glitch(0.4, 0.2))
        m.add("sfx", 33.0, A.shatter()); m.add("sfx", 33.0, A.boom(1.5, 0.6))
        m.add("music", 33, A.drums(5, 120, 0.4, 2)); m.add("music", 33, A.ostinato(5, 110, 120, 0.1))
        m.add("sfx", 38.0, A.glitch(1.0)); m.add("music", 38, A.drone(7, 41.2, 0.2))
        m.add("sfx", 42.0, A.boom(3, 0.9))
        silence = []
    elif ep == 2:
        m.add("music", 0, A.drone(12, 55, 0.15)); m.add("music", 4.5, A.pad(ama, 7.5, 0.05))
        m.add("sfx", 5.0, A.whoosh(1.2, 0.4, False)); m.add("sfx", 5.3, A.glitch(0.6, 0.25))
        m.add("music", 12, A.drums(21.5, 120, 0.45, 2)); m.add("music", 12, A.ostinato(21.5, 110, 120, 0.1))
        m.add("music", 17, A.pad(am, 16, 0.04))
        for tt, f in ((17.2, 330), (18.6, 392), (22.7, 440), (24.0, 494), (28.2, 523), (29.4, 587)):
            m.add("sfx", tt, A.power_zap(f, 0.6, 0.2))
        m.add("music", 31.0, A.riser(2.5, 0.25))
        m.add("sfx", 33.5, A.boom(2.5, 1.0)); m.add("sfx", 33.6, A.whoosh(1.5, 0.6, False))
        m.add("sfx", 35.5, A.shatter(1.0, 0.45))
        m.add("music", 34, A.drone(3.5, 41.2, 0.2))
        m.add("sfx", 39.5, A.glitch(0.5, 0.2))
        for tt in np.arange(39, 45, 0.9):
            m.add("sfx", tt, A.heartbeat(1, 0.6))
        m.add("sfx", 43.0, A.boom(2.5, 0.8))
        silence = [(37.5, 45)]
    else:
        m.add("music", 0, A.drone(10, 41.2, 0.08))
        m.add("sfx", 1.2, A.phone_dead()); m.add("sfx", 2.8, A.breath(0.12))
        for tt in np.arange(5, 9.5, 1.0):
            m.add("sfx", tt, A.heartbeat(1, 0.45))
        m.add("music", 8.3, A.riser(1.7, 0.3))
        m.add("sfx", 10.0, A.boom(2, 0.9)); m.add("sfx", 10.0, A.power_zap(220, 2.5, 0.25))
        hero = [[146.83, 185.0, 220.0], [164.81, 207.65, 246.94], [185.0, 220.0, 277.18], [110.0, 138.59, 164.81]]
        for i, tt in enumerate(np.arange(10, 33, 2.0)):
            m.add("music", tt, A.pad(hero[i % 4], 2.2, 0.07, 6, 0.05, 0.3))
        m.add("music", 15.5, A.drums(17.5, 120, 0.4, 2)); m.add("music", 15.5, A.ostinato(17.5, 146.83, 120, 0.07))
        for i, f in enumerate((330, 392, 440, 494, 523, 587)):
            m.add("sfx", 23.4 + 0.55 * i, A.power_zap(f, 0.5, 0.18))
        m.add("music", 26.5, A.riser(1.5, 0.3))
        m.add("sfx", 28.0, A.boom(2.5, 1.0)); m.add("sfx", 28.3, A.shatter(1.5, 0.3))
        m.add("sfx", 28.8, A.crowd(5, 0.3))
        warm = [[110.0, 138.59, 164.81], [146.83, 185.0, 220.0], [123.47, 155.56, 185.0], [110.0, 138.59, 164.81]]
        for i, tt in enumerate(np.arange(33, 45, 3.0)):
            m.add("music", tt, A.pad(warm[i % 4], 3.4, 0.06, 10, 0.4, 0.8))
        m.add("sfx", 39.8, A.ping(1318, 0.2)); m.add("sfx", 40.0, A.ping(1760, 0.15))
        silence = []
    for at, name, bosan in cfg["vo"]:
        m.add("vo", at, A.load_audio(vo(name), bosan))
    return m.render(silence)


# ---------------------------------------------------------------- grafik teks
def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines


def sub_img(text, color):
    im = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(F_SUB, 60)
    lines = wrap(d, text.upper(), f, 900)
    y = 420 - len(lines) * 76 - 10
    for ln in lines:
        x = (W - d.textlength(ln, font=f)) / 2
        d.text((x, y), ln, font=f, fill=color, stroke_width=7, stroke_fill=(0, 0, 0))
        y += 76
    return im


def stripe(d, x, y, w, h):
    sw = w / 4
    for i, c in enumerate(LOGO_STRIPE):
        d.polygon([(x + i * sw + 10, y), (x + (i + 1) * sw + 6, y), (x + (i + 1) * sw - 4, y + h), (x + i * sw, y + h)], fill=c)


def title_img(ep_label, name):
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f1, f2, f3 = font(F_SMALL, 40), font(F_TITLE, 104), font(F_SUB, 46)
    d.text((W / 2, 70), "MISI CUTI", font=f1, fill=CYAN, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((W / 2, 150), ep_label, font=f3, fill=WHITE, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    lines = wrap(d, name, f2, 960)
    y = 250
    for ln in lines:
        d.text((W / 2, y), ln, font=f2, fill=YELLOW, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
        y += 112
    stripe(d, W / 2 - 160, y - 30, 320, 18)
    return im


def tag_img(text, alert=False):
    f = font(F_SUB if alert else F_SMALL, 42)
    tmp = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    tw = tmp.textlength(text, font=f)
    im = Image.new("RGBA", (W, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    bx0, bx1 = (W - tw) / 2 - 36, (W + tw) / 2 + 36
    col = (230, 30, 40) if alert else CYAN
    d.rectangle([bx0, 40, bx1, 120], fill=(5, 10, 30, 200), outline=col, width=4)
    d.text((W / 2, 80), text, font=f, fill=(255, 80, 80) if alert else WHITE, anchor="mm")
    return im


def name_img(name):
    f = font(F_TITLE, 70)
    im = Image.new("RGBA", (W, 160), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 70), "EJEN " + name, font=f, fill=WHITE, anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
    stripe(d, W / 2 - 110, 120, 220, 12)
    return im


_logo = None


def logo(width):
    global _logo
    if _logo is None:
        _logo = Image.open(os.path.join(ROOT, "01_Logo/Logo_PAKAR.png")).convert("RGBA")
    h = int(_logo.height * width / _logo.width)
    return _logo.resize((width, h), Image.LANCZOS)


def bersambung_img(next_ep):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((W / 2, 860), "BERSAMBUNG…", font=font(F_TITLE, 110), fill=WHITE, anchor="mm",
           stroke_width=8, stroke_fill=(0, 0, 0))
    d.text((W / 2, 980), next_ep, font=font(F_SUB, 50), fill=YELLOW, anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    lg = logo(420)
    im.alpha_composite(lg, ((W - lg.width) // 2, 1080))
    return im


def end_img():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # kotak gelap lembut di bahagian atas supaya teks jelas atas dinding bilik
    shade = Image.new("RGBA", (W, 900), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    for y in range(900):
        a = int(170 * (1 - y / 900) ** 1.2)
        sd.line([(0, y), (W, y)], fill=(5, 10, 35, a))
    im.alpha_composite(shade, (0, 0))
    lg = logo(700)
    im.alpha_composite(lg, ((W - lg.width) // 2, 270))
    d = ImageDraw.Draw(im)
    f = font(F_TITLE, 84)
    y = 270 + lg.height + 70
    for ln in ("CUTI NI, KAU NAK", "CIPTA APA?"):
        d.text((W / 2, y), ln, font=f, fill=WHITE, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
        y += 96
    fd = font(F_SUB, 46)
    txt = "5–31 DISEMBER 2026"
    tw = d.textlength(txt, font=fd)
    d.rounded_rectangle([(W - tw) / 2 - 34, y - 6, (W + tw) / 2 + 34, y + 70], 36, fill=YELLOW)
    d.text((W / 2, y + 32), txt, font=fd, fill=(10, 20, 60), anchor="mm")
    return im


# ---------------------------------------------------------------- imej & kesan
def load_panel(n):
    im = Image.open(panel(n)).convert("RGB")
    bw = int(W * OVER)
    bh = int(bw * im.height / im.width)
    return np.asarray(im.resize((bw, bh), Image.LANCZOS))


def vignette_mask():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    return np.clip(1.15 - 0.45 * r ** 2, 0.35, 1)[..., None].astype(np.float32)


VIG = None


def ease(t):
    return t * t * (3 - 2 * t)


def cam_frame(src, cam, p, shake=0.0, rnd=None):
    z0, z1, px0, py0, px1, py1 = cam
    e = ease(p)
    z = z0 + (z1 - z0) * e
    px, py = px0 + (px1 - px0) * e, py0 + (py1 - py0) * e
    bh, bw = src.shape[:2]
    # z=1 = seluruh imej; z>1 = zum ke dalam
    cw = min(bw, bw / z)
    ch = cw * H / W
    ch = min(ch, bh)
    cx = bw / 2 + px * (bw - cw) / 2
    cy = bh / 2 + py * (bh - ch) / 2
    if shake and rnd is not None:
        cx += rnd.uniform(-1, 1) * shake * bw * 0.012
        cy += rnd.uniform(-1, 1) * shake * bh * 0.008
    x0 = int(np.clip(cx - cw / 2, 0, bw - cw))
    y0 = int(np.clip(cy - ch / 2, 0, bh - ch))
    crop = Image.fromarray(src[y0:y0 + int(ch), x0:x0 + int(cw)])
    return np.asarray(crop.resize((W, H), Image.BILINEAR)).astype(np.float32)


def glitch_fx(fr, rnd, strength=1.0):
    out = fr.copy()
    sh = int(rnd.integers(6, 24) * strength)
    out[..., 0] = np.roll(fr[..., 0], sh, axis=1)
    out[..., 2] = np.roll(fr[..., 2], -sh, axis=1)
    for _ in range(int(rnd.integers(2, 6))):
        y = int(rnd.integers(0, H - 60)); h = int(rnd.integers(10, 60))
        out[y:y + h] = np.roll(out[y:y + h], int(rnd.integers(-80, 80) * strength), axis=1)
    out[..., :] = out * 0.85 + np.array([150, 120, 190]) * 0.15
    return out


def shot_frame(shot, src, t, rnd):
    n, s, e, cam, fx, _ = shot
    p = (t - s) / (e - s)
    shake = 0.0
    if "shake" in fx:
        shake = max(0.0, 1.0 - (t - s) / 1.5) * 1.0 + 0.15
    elif "shake_soft" in fx:
        shake = 0.25
    if isinstance(src, ClipReader):
        # klip Flow sudah ada gerakan kamera sendiri
        fr = src.frame(t - s)
        if shake:
            fr = clip_shake(fr, shake, rnd)
    else:
        fr = cam_frame(src, cam, p, shake, rnd)
    if "desat" in fx:
        g = fr.mean(axis=2, keepdims=True)
        k = min(1.0, (t - s) / 2.0) * 0.55
        fr = fr * (1 - k) + g * k
    if "golden" in fx:
        fr = fr * np.array([1.08, 0.98, 0.82]) + np.array([18, 10, 0])
    if "alarm" in fx:
        pulse = 0.5 + 0.5 * np.sin((t - s) * 2 * np.pi * 1.2)
        fr = fr * (1 - 0.12 * pulse) + np.array([255, 0, 0]) * 0.12 * pulse
    if "vignette" in fx:
        fr = fr * VIG
    if "glitch" in fx and rnd.random() < 0.22:
        fr = glitch_fx(fr, rnd, 1.0)
    elif "glitch_soft" in fx and rnd.random() < 0.08:
        fr = glitch_fx(fr, rnd, 0.5)
    if "flash_in" in fx and t - s < 0.5:
        k = 1 - (t - s) / 0.5
        fr = fr * (1 - k) + 255 * k
    return fr


def alpha_over(base, ov, x, y, a):
    """Tampal RGBA ov ke atas base (numpy float) dengan kelegapan a."""
    if a <= 0:
        return base
    arr = np.asarray(ov).astype(np.float32)
    h, w = arr.shape[:2]
    y0, y1 = max(0, y), min(H, y + h)
    x0, x1 = max(0, x), min(W, x + w)
    if y0 >= y1 or x0 >= x1:
        return base
    region = arr[y0 - y:y1 - y, x0 - x:x1 - x]
    al = region[..., 3:4] / 255.0 * a
    base[y0:y1, x0:x1] = base[y0:y1, x0:x1] * (1 - al) + region[..., :3] * al
    return base


def fade_alpha(t, s, e, fi=0.2, fo=0.2):
    if t < s or t > e:
        return 0.0
    return float(min(1.0, (t - s) / fi if fi else 1, (e - t) / fo if fo else 1))


# ---------------------------------------------------------------- render
def render(ep, preview=False):
    global VIG
    VIG = vignette_mask()
    cfg = EPISODES[ep]
    out_dir = os.path.join(ROOT, "video")
    os.makedirs(out_dir, exist_ok=True)
    use_flow = all(flow_clip(sh[0]) for sh in cfg["shots"])
    out = os.path.join(out_dir, "MISI_CUTI_EP%d%s.mp4" % (ep, "_FLOW" if use_flow else ""))

    print("EP%d: audio…" % ep, flush=True)
    wav = os.path.join(out_dir, "_ep%d.f32" % ep)
    build_audio(ep, cfg).tofile(wav)

    print("EP%d: grafik…" % ep, flush=True)
    if use_flow:
        print("EP%d: guna klip Google Flow" % ep, flush=True)
        srcs = {sh[0]: ClipReader(flow_clip(sh[0])) for sh in cfg["shots"]}
    else:
        srcs = {sh[0]: load_panel(sh[0]) for sh in cfg["shots"]}
    subs = [(s, e, sub_img(tx, c)) for s, e, tx, c in cfg["subs"]]
    texts = []
    for s, e, kind, val in cfg["txt"]:
        if kind == "title":
            texts.append((s, e, title_img(*cfg["title"]), 0, 260, 0.3, 0.4))
        elif kind == "tag":
            texts.append((s, e, tag_img(val), 0, 300, 0.2, 0.2))
        elif kind == "alert":
            texts.append((s, e, tag_img(val, True), 0, 300, 0.1, 0.2))
        elif kind == "names":
            step = (e - s) / len(val)
            for i, nm in enumerate(val):
                texts.append((s + i * step, s + (i + 1) * step, name_img(nm), 0, 1240, 0.08, 0.08))
        elif kind == "bersambung":
            texts.append((s, e, bersambung_img(val), 0, 0, 0.5, 0.01))
        elif kind == "end":
            texts.append((s, e, end_img(), 0, 0, 0.8, 0.01))
    darken = [(s, e) for s, e, k, _ in cfg["txt"] if k == "bersambung"]

    vf = ["-vf", "scale=540:960"] if preview else []
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
           "-f", "f32le", "-ar", str(A.SR), "-ac", "1", "-i", wav,
           *vf, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-shortest", "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    rnd = np.random.default_rng(ep)
    shots = cfg["shots"]
    nframes = int(DUR * FPS)
    XF = 0.3
    for fi in range(nframes):
        t = fi / FPS
        idx = max(i for i, sh in enumerate(shots) if sh[1] <= t)
        sh = shots[idx]
        fr = shot_frame(sh, srcs[sh[0]], t, rnd)
        since = t - sh[1]
        if sh[5] == "fade" and since < XF and idx > 0:
            prev = shots[idx - 1]
            pf = shot_frame(prev, srcs[prev[0]], min(t, prev[2] - 1e-3), rnd)
            k = since / XF
            fr = pf * (1 - k) + fr * k
        elif sh[5] == "black" and since < 0.5:
            fr = fr * (since / 0.5)
        for s, e in darken:
            if t >= s:
                fr = fr * (1 - 0.65 * min(1, (t - s) / 0.6))
        for s, e, im in subs:
            a = fade_alpha(t, s, e, 0.08, 0.12)
            if a:
                fr = alpha_over(fr, im, 0, 1500 - 420 + 10, a)
        for s, e, im, x, y, fi_, fo in texts:
            a = fade_alpha(t, s, e, fi_, fo)
            if a:
                fr = alpha_over(fr, im, x, y, a)
        if t > DUR - 0.25:
            fr = fr * ((DUR - t) / 0.25) if ep != 3 else fr
        proc.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
        if fi % 150 == 0:
            print("  %.0fs" % t, flush=True)
    proc.stdin.close()
    proc.wait()
    for src in srcs.values():
        if isinstance(src, ClipReader):
            src.close()
    os.remove(wav)
    print("siap:", out, flush=True)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    eps = [int(a) for a in args] or [1, 2, 3]
    for e in eps:
        render(e, "--preview" in sys.argv)
