# P.A.K.A.R — Video Animasi Promosi

Aset, storyboard dan rujukan untuk video animasi promosi **P.A.K.A.R (Program Asas Kemahiran AI Remaja)** anjuran Kagum Academy. Program berlangsung pada 5–31 Disember 2026.

## Dokumen utama

| Dokumen | Dalam repo | Versi dalam talian |
| --- | --- | --- |
| Skrip animasi (storyline AIDA) | [`docs/01_Skrip_Animasi_AIDA.md`](docs/01_Skrip_Animasi_AIDA.md) | https://claude.ai/artifact/BAMtsy74fp16nx2yDpcSVW |
| PRD video animasi | [`docs/02_PRD_Video_Animasi.md`](docs/02_PRD_Video_Animasi.md) | https://claude.ai/artifact/39SF7VZCynPN8tJitLWW1C |
| Skrip aksi: Serangan Virus BOSAN | [`docs/03_Skrip_Aksi_Virus_BOSAN.md`](docs/03_Skrip_Aksi_Virus_BOSAN.md) | https://claude.ai/artifact/3k4sAhAwDtpEMyyAgd7VrL |
| Skrip drama mini-siri "MISI CUTI" (3 × 45 s, soft-sell) | [`docs/04_Skrip_Drama_MISI_CUTI.md`](docs/04_Skrip_Drama_MISI_CUTI.md) | — |
| Prompt ChatGPT storyboard "MISI CUTI" (27 imej) | [`docs/05_Prompt_ChatGPT_Storyboard.md`](docs/05_Prompt_ChatGPT_Storyboard.md) | — |
| Storyboard asal (60 s, 9:16) | [`storyboard/Storyboard_PAKAR_60s.pdf`](storyboard/Storyboard_PAKAR_60s.pdf) | — |
| Storyboard aksi (60 s, 9:16) | [`storyboard_aksi/Storyboard_Aksi_BOSAN_60s.pdf`](storyboard_aksi/Storyboard_Aksi_BOSAN_60s.pdf) | — |
| Video rujukan TikTok + analisis | [`rujukan/video_tiktok/`](rujukan/video_tiktok/) | — |
| Panduan pakej aset | [`docs/BACA_SAYA.txt`](docs/BACA_SAYA.txt) | — |

Versi dalam talian ialah sumber utama. Jika doc dalam talian dikemas kini, salinan Markdown dalam `docs/` perlu dikemas kini juga.

## Struktur repo

```
01_Logo/             Logo P.A.K.A.R (PNG lutsinar)
02_Watak/            7 watak Skuad Ejen P.A.K.A.R (PNG lutsinar)
03_Poster/           Poster utama + 6 poster modul
04_Video_Rujukan/    Video promo sedia ada (talking head, 65 s)
05_Rujukan_Watak/    Helaian rujukan watak berlabel
docs/                Skrip asal, PRD, skrip aksi (Markdown) + BACA_SAYA
rujukan/video_tiktok/ 6 video rujukan gaya + helaian frame
storyboard/          Storyboard versi asal (PNG, PDF, panel babak/)
storyboard_aksi/     Storyboard versi aksi Virus BOSAN (PNG, PDF, panel babak/)
tools/               Skrip Python (Pillow) untuk menjana semula storyboard
```

## Skuad Ejen P.A.K.A.R

| Kod ejen | Nama | Misi / modul |
| --- | --- | --- |
| Ejen PIXEL | Zaf | Ketua Teras (tiada modul) |
| Ejen KONSOL | Danial | AI Game Builder |
| Ejen PALET | Aira | Creative Visual |
| Ejen MINDA | Ijat | Smart Ulangkaji AI |
| Ejen LENSA | Rayyan | Video Claude AI |
| Ejen LAMAN | Sofea | Pembangunan Website |
| Ejen PENTAS | Mira | Slaid Pembentangan |

Watak yang perlu direka baharu: **Haikal** (protagonis, kemudian Ejen PERINTIS) dan **Ibu Haikal**. Dalam storyboard, kedua-duanya ditunjukkan sebagai siluet.

## Struktur AIDA (60 s)

| Masa | Fasa | Babak |
| --- | --- | --- |
| 0:00–0:08 | Attention | 1–2: Haikal bosan; Ejen PIXEL tarik masuk ikut telefon |
| 0:08–0:24 | Interest | 3–5: Markas P.A.K.A.R; enam ejen misi; mesra pemula |
| 0:24–0:46 | Desire | 6–8: Haikal bina game sendiri; Ibu bangga; sijil, serendah RM39 |
| 0:46–1:00 | Action | 9–10: Haikal jadi Ejen PERINTIS; imbas QR / WhatsApp |

## Jana semula storyboard

```bash
pip install pillow
python3 tools/storyboard.py . storyboard_out
python3 tools/storyboard_aksi.py . storyboard_aksi_out
```

## Hubungi

Helpdesk P.A.K.A.R (WhatsApp): 012-860 9211 · 011-2851 1241 · www.kagumgroup.com
