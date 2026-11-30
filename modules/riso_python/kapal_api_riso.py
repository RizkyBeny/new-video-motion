"""Pure-Python 59.5s (1080x1920 @ 24fps, drawings on twos) Risograph Procedural Video
for 'Sejarah Kopi Kapal Api' synced to vo_mixed.wav and word-level timestamps.
"""

from __future__ import annotations

import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from modules.riso_python.faraday_3d import make_camera
from modules.riso_python.press import RisoPress

WORD_CUES = [
    {"t": 0.0, "words": ["Kenapa", "kopi", "legendaris"], "active": 0},
    {"t": 0.74, "words": ["Kenapa", "kopi", "legendaris"], "active": 1},
    {"t": 1.06, "words": ["Kenapa", "kopi", "legendaris"], "active": 2},
    {"t": 1.52, "words": ["Indonesia", "pakai", "logo"], "active": 0},
    {"t": 2.18, "words": ["Indonesia", "pakai", "logo"], "active": 1},
    {"t": 3.14, "words": ["Indonesia", "pakai", "logo"], "active": 2},
    {"t": 3.8, "words": ["kapal", "uap", "tahun"], "active": 0},
    {"t": 4.04, "words": ["kapal", "uap", "tahun"], "active": 1},
    {"t": 4.52, "words": ["kapal", "uap", "tahun"], "active": 2},
    {"t": 4.98, "words": ["1927?", "Semua", "berawal"], "active": 0},
    {"t": 8.06, "words": ["1927?", "Semua", "berawal"], "active": 1},
    {"t": 8.48, "words": ["1927?", "Semua", "berawal"], "active": 2},
    {"t": 9.04, "words": ["di", "Pabean,", "Surabaya."], "active": 0},
    {"t": 9.16, "words": ["di", "Pabean,", "Surabaya."], "active": 1},
    {"t": 9.98, "words": ["di", "Pabean,", "Surabaya."], "active": 2},
    {"t": 11.78, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 0},
    {"t": 12.06, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 1},
    {"t": 12.66, "words": ["Tiga", "bersaudara", "mendirikan"], "active": 2},
    {"t": 13.16, "words": ["pabrik", "kopi", "sederhana,"], "active": 0},
    {"t": 13.52, "words": ["pabrik", "kopi", "sederhana,"], "active": 1},
    {"t": 13.78, "words": ["pabrik", "kopi", "sederhana,"], "active": 2},
    {"t": 14.92, "words": ["bernama", "Hap", "Hoo"], "active": 0},
    {"t": 15.36, "words": ["bernama", "Hap", "Hoo"], "active": 1},
    {"t": 15.98, "words": ["bernama", "Hap", "Hoo"], "active": 2},
    {"t": 17.58, "words": ["Tjan.", "Kopinya", "dijajakan"], "active": 0},
    {"t": 18.18, "words": ["Tjan.", "Kopinya", "dijajakan"], "active": 1},
    {"t": 18.74, "words": ["keliling", "kampung", "dan"], "active": 0},
    {"t": 19.04, "words": ["keliling", "kampung", "dan"], "active": 1},
    {"t": 19.56, "words": ["keliling", "kampung", "dan"], "active": 2},
    {"t": 19.72, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 0},
    {"t": 20.22, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 1},
    {"t": 20.52, "words": ["Pelabuhan", "Tanjung", "Perak"], "active": 2},
    {"t": 20.86, "words": ["dengan", "sepeda", "onthel,"], "active": 0},
    {"t": 21.2, "words": ["dengan", "sepeda", "onthel,"], "active": 1},
    {"t": 21.6, "words": ["dengan", "sepeda", "onthel,"], "active": 2},
    {"t": 22.46, "words": ["menyapa", "para", "pelaut."], "active": 0},
    {"t": 22.86, "words": ["menyapa", "para", "pelaut."], "active": 1},
    {"t": 23.06, "words": ["menyapa", "para", "pelaut."], "active": 2},
    {"t": 24.4, "words": ["Melihat", "kapal", "uap"], "active": 0},
    {"t": 25.02, "words": ["Melihat", "kapal", "uap"], "active": 1},
    {"t": 25.36, "words": ["Melihat", "kapal", "uap"], "active": 2},
    {"t": 25.56, "words": ["megah", "yang", "jadi"], "active": 0},
    {"t": 25.92, "words": ["megah", "yang", "jadi"], "active": 1},
    {"t": 26.18, "words": ["megah", "yang", "jadi"], "active": 2},
    {"t": 26.38, "words": ["simbol", "harapan", "dan"], "active": 0},
    {"t": 26.66, "words": ["simbol", "harapan", "dan"], "active": 1},
    {"t": 27.1, "words": ["simbol", "harapan", "dan"], "active": 2},
    {"t": 27.32, "words": ["kemajuan,", "Soedomo", "memilih"], "active": 0},
    {"t": 28.8, "words": ["kemajuan,", "Soedomo", "memilih"], "active": 1},
    {"t": 29.34, "words": ["kemajuan,", "Soedomo", "memilih"], "active": 2},
    {"t": 29.78, "words": ["Kapal", "Api", "sebagai"], "active": 0},
    {"t": 30.08, "words": ["Kapal", "Api", "sebagai"], "active": 1},
    {"t": 30.52, "words": ["Kapal", "Api", "sebagai"], "active": 2},
    {"t": 30.96, "words": ["identitas", "baru.", "Uniknya,"], "active": 0},
    {"t": 31.54, "words": ["identitas", "baru.", "Uniknya,"], "active": 1},
    {"t": 32.56, "words": ["identitas", "baru.", "Uniknya,"], "active": 2},
    {"t": 33.76, "words": ["pabrik", "induknya", "justru"], "active": 0},
    {"t": 33.98, "words": ["pabrik", "induknya", "justru"], "active": 1},
    {"t": 34.48, "words": ["pabrik", "induknya", "justru"], "active": 2},
    {"t": 34.84, "words": ["bangkrut", "di", "tahun"], "active": 0},
    {"t": 35.26, "words": ["bangkrut", "di", "tahun"], "active": 1},
    {"t": 35.46, "words": ["bangkrut", "di", "tahun"], "active": 2},
    {"t": 35.7, "words": ["1980.", "Tapi", "Kapal"], "active": 0},
    {"t": 38.16, "words": ["1980.", "Tapi", "Kapal"], "active": 1},
    {"t": 39.04, "words": ["1980.", "Tapi", "Kapal"], "active": 2},
    {"t": 39.52, "words": ["Api", "malah", "melesat,"], "active": 0},
    {"t": 39.8, "words": ["Api", "malah", "melesat,"], "active": 1},
    {"t": 40.0, "words": ["Api", "malah", "melesat,"], "active": 2},
    {"t": 40.82, "words": ["lewat", "inovasi", "kemasan."], "active": 0},
    {"t": 41.06, "words": ["lewat", "inovasi", "kemasan."], "active": 1},
    {"t": 41.56, "words": ["lewat", "inovasi", "kemasan."], "active": 2},
    {"t": 43.48, "words": ["Dari", "pelabuhan", "kecil,"], "active": 0},
    {"t": 43.84, "words": ["Dari", "pelabuhan", "kecil,"], "active": 1},
    {"t": 44.24, "words": ["Dari", "pelabuhan", "kecil,"], "active": 2},
    {"t": 45.02, "words": ["tahun", "1985,", "mereka"], "active": 0},
    {"t": 45.2, "words": ["tahun", "1985,", "mereka"], "active": 1},
    {"t": 47.58, "words": ["tahun", "1985,", "mereka"], "active": 2},
    {"t": 47.82, "words": ["menembus", "Arab", "Saudi,"], "active": 0},
    {"t": 48.3, "words": ["menembus", "Arab", "Saudi,"], "active": 1},
    {"t": 48.58, "words": ["menembus", "Arab", "Saudi,"], "active": 2},
    {"t": 49.46, "words": ["lalu", "Hong", "Kong,"], "active": 0},
    {"t": 49.66, "words": ["lalu", "Hong", "Kong,"], "active": 1},
    {"t": 49.86, "words": ["lalu", "Hong", "Kong,"], "active": 2},
    {"t": 50.54, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 0},
    {"t": 51.34, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 1},
    {"t": 51.58, "words": ["Malaysia,", "hingga", "Taiwan."], "active": 2},
    {"t": 52.86, "words": ["Dari", "satu", "sepeda"], "active": 0},
    {"t": 53.7, "words": ["Dari", "satu", "sepeda"], "active": 1},
    {"t": 54.04, "words": ["Dari", "satu", "sepeda"], "active": 2},
    {"t": 54.36, "words": ["onthel,", "lahir", "rasa"], "active": 0},
    {"t": 55.22, "words": ["onthel,", "lahir", "rasa"], "active": 1},
    {"t": 55.44, "words": ["onthel,", "lahir", "rasa"], "active": 2},
    {"t": 55.66, "words": ["yang", "bertahan", "hampir"], "active": 0},
    {"t": 55.84, "words": ["yang", "bertahan", "hampir"], "active": 1},
    {"t": 56.28, "words": ["yang", "bertahan", "hampir"], "active": 2},
    {"t": 56.76, "words": ["seabad.", "Kopi", "favoritmu"], "active": 0},
    {"t": 58.02, "words": ["seabad.", "Kopi", "favoritmu"], "active": 1},
    {"t": 58.34, "words": ["seabad.", "Kopi", "favoritmu"], "active": 2},
    {"t": 58.84, "words": ["yang", "mana?"], "active": 0},
    {"t": 58.94, "words": ["yang", "mana?"], "active": 1},
]


def _circle_pts(cx: float, cy: float, r: float, n: int = 36) -> list[tuple[float, float]]:
    return [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def _draw_steamship(press: RisoPress, cx: float, cy: float, scale: float, t: float) -> None:
    s = scale
    # Hull
    hull = [(cx - 280*s, cy), (cx + 280*s, cy), (cx + 220*s, cy + 100*s), (cx - 240*s, cy + 100*s)]
    press.fill_polygon(hull, {"navy": 0.95, "blue.s": 0.4}, knockout=True)
    # Red/Pink waterline stripe
    stripe = [(cx - 255*s, cy + 55*s), (cx + 245*s, cy + 55*s), (cx + 230*s, cy + 85*s), (cx - 245*s, cy + 85*s)]
    press.fill_polygon(stripe, {"pink": 0.9}, knockout=True)
    # Cabin deck
    deck = [(cx - 160*s, cy - 80*s), (cx + 150*s, cy - 80*s), (cx + 180*s, cy), (cx - 190*s, cy)]
    press.fill_polygon(deck, {"yellow": 0.9}, knockout=True)
    # 2 Smokestacks
    for ox in (-70*s, 55*s):
        stack = [(cx + ox - 28*s, cy - 190*s), (cx + ox + 28*s, cy - 190*s), (cx + ox + 34*s, cy - 80*s), (cx + ox - 34*s, cy - 80*s)]
        press.fill_polygon(stack, {"pink": 0.95, "navy.s": 0.35}, knockout=True)
        # Rising smoke rings
        for k in range(3):
            phase = (t * 0.9 + k * 0.33) % 1.0
            sx = cx + ox - phase * 110 * s
            sy = cy - 210*s - phase * 170 * s
            sr = (24 + phase * 42) * s
            press.fill_polygon(_circle_pts(sx, sy, sr, 24), {"yellow.s": max(0.15, 0.75 - phase * 0.6)}, knockout=False)


def _draw_waves(press: RisoPress, y_base: float, t: float) -> None:
    for row, (amp, speed, spec) in enumerate([
        (24, 1.8, {"blue.s": 0.85, "navy.s": 0.35}),
        (18, -2.3, {"navy": 0.85}),
    ]):
        pts = [(0, 1920)]
        for x in range(0, 1081, 30):
            y = y_base + row * 65 + amp * math.sin(x * 0.015 + t * speed)
            pts.append((x, y))
        pts.append((1080, 1920))
        press.fill_polygon(pts, spec, knockout=False)


def draw_kapal_api_frame(press: RisoPress, t: float) -> tuple[str, str]:
    """Draw 1 frame of Kopi Kapal Api in Risograph style. Returns (act_kicker, act_title)."""
    # Shared night-blue riso ground
    press.fill_polygon([(0, 0), (1080, 0), (1080, 1920), (0, 1920)], {"blue": 0.92}, knockout=False)
    press.fill_polygon([(0, 0), (1080, 0), (1080, 460), (0, 400)], {"navy.s": 0.65}, knockout=False)

    if t < 8.48:
        # ACT 1: Hook — Tanjung Perak 1927 Steamship
        _draw_steamship(press, 540 + 30 * math.sin(t * 0.8), 780 + 18 * math.sin(t * 1.4), 1.35, t)
        _draw_waves(press, 890, t)
        return "ARSIP REPEC • 1927", "KAPAL UAP TANJUNG PERAK"

    if t < 18.18:
        # ACT 2: 3 Brothers + Rotating Roaster Drum
        lt = t - 8.48
        # 3 Silhouettes
        for i, ox in enumerate((-240, 0, 240)):
            cx = 540 + ox
            press.fill_polygon(_circle_pts(cx, 500, 72, 24), {"yellow": 0.95}, knockout=True)
            torso = [(cx - 85, 585), (cx + 85, 585), (cx + 105, 810), (cx - 105, 810)]
            press.fill_polygon(torso, {"pink": 0.85, "navy.s": 0.35}, knockout=True)
        # Rotating coffee roaster drum
        press.fill_polygon(_circle_pts(540, 1080, 175, 36), {"yellow.s": 0.9, "pink.s": 0.55}, knockout=True)
        for k in range(6):
            ang = lt * 2.2 + k * math.pi / 3
            px = 540 + 125 * math.cos(ang)
            py = 1080 + 125 * math.sin(ang)
            press.fill_polygon(_circle_pts(px, py, 24, 16), {"navy": 0.95}, knockout=True)
        return "PABEAN, SURABAYA • 1927", "HAP HOO TJAN (3 BERSAUDARA)"

    if t < 25.56:
        # ACT 3: Onthel Bicycle Rolling Along Pier
        lt = t - 18.18
        bx = 540 + 40 * math.sin(lt * 1.2)
        by = 980
        for wx in (bx - 210, bx + 210):
            press.stroke_polyline(_circle_pts(wx, by, 130, 32) + [(wx + 130, by)], 14, {"yellow": 0.95}, knockout=True)
            for s in range(6):
                a = lt * 4.5 + s * math.pi / 3
                press.stroke_polyline([(wx, by), (wx + 125 * math.cos(a), by + 125 * math.sin(a))], 5, {"pink.s": 0.85})
        # Frame + coffee box
        press.stroke_polyline([(bx - 210, by), (bx - 40, by - 170), (bx + 170, by - 170), (bx + 210, by), (bx - 40, by), (bx - 210, by)], 14, {"pink": 0.95})
        press.fill_polygon([(bx - 290, by - 250), (bx - 120, by - 250), (bx - 120, by - 120), (bx - 290, by - 120)], {"yellow": 0.9}, knockout=True)
        press.stroke_polyline([(80, by + 135), (1000, by + 135)], 10, {"navy": 0.9})
        return "KELILING KAMPUNG & PELABUHAN", "SEPEDA ONTHEL • PARA PELAUT"

    if t < 32.56:
        # ACT 4: Soedomo's Hope Medallion + Radiating Rays
        lt = t - 25.56
        for k in range(12):
            a = k * math.pi / 6 + lt * 0.25
            pts = [(540, 740), (540 + 520 * math.cos(a - 0.08), 740 + 520 * math.sin(a - 0.08)), (540 + 520 * math.cos(a + 0.08), 740 + 520 * math.sin(a + 0.08))]
            press.fill_polygon(pts, {"yellow.s": 0.45}, knockout=False)
        press.fill_polygon(_circle_pts(540, 740, 320, 48), {"navy": 0.95}, knockout=True)
        _draw_steamship(press, 540, 770, 0.85, t)
        return "SOEDOMO • PT. SANTOS JAYA ABADI", "SIMBOL HARAPAN & KEMAJUAN"

    if t < 44.24:
        # ACT 5: 1980s Turning Point Chart (Hap Hoo Tjan Falls vs Kapal Api Rises)
        lt = min(1.0, (t - 32.56) / 6.0)
        # Grid lines
        for gy in (520, 720, 920, 1120):
            press.stroke_polyline([(140, gy), (940, gy)], 3, {"navy.s": 0.7})
        # Falling curve (Hap Hoo Tjan)
        fall_pts = [(160 + i * 75, 580 + (i ** 1.4) * 24) for i in range(int(2 + lt * 9))]
        if len(fall_pts) >= 2:
            press.stroke_polyline(fall_pts, 14, {"navy": 0.95})
        # Skyrocketing curve (Kapal Api)
        rise_pts = [(160 + i * 75, 1080 - (i ** 1.45) * 26) for i in range(int(2 + lt * 9))]
        if len(rise_pts) >= 2:
            press.stroke_polyline(rise_pts, 16, {"yellow": 0.98, "pink.s": 0.55})
            lx, ly = rise_pts[-1]
            press.fill_polygon(_circle_pts(lx, ly, 26, 20), {"pink": 1.0}, knockout=True)
        return "TITIK BALIK ERA 1980-AN", "INOVASI KEMASAN MELESAT"

    if t < 53.70:
        # ACT 6: 3D Rotating Globe + Export Arcs (1985-1987)
        lt = t - 44.24
        proj = make_camera(eye=(0.0, 0.8, 7.5), target=(0.0, 0.0, 0.0), flen=1200.0, center=(540.0, 760.0))
        R = 2.2
        press.fill_polygon(_circle_pts(540, 760, 355, 48), {"navy": 0.95}, knockout=True)
        # Longitude rings rotating
        for lon_deg in range(0, 180, 30):
            lon = math.radians(lon_deg) + lt * 0.45
            ring = []
            for lat in np.linspace(-math.pi / 2, math.pi / 2, 30):
                x = R * math.cos(lat) * math.cos(lon)
                y = R * math.sin(lat)
                z = R * math.cos(lat) * math.sin(lon)
                if z >= -0.2:
                    ring.append(proj((x, y, z))[:2])
            if len(ring) >= 2:
                press.stroke_polyline(ring, 5, {"blue.s": 0.9, "yellow.s": 0.4})
        # Glowing export arcs from Surabaya to Arab Saudi, Hong Kong, Taiwan
        for i, target_pt in enumerate([(260, 620), (800, 560), (860, 680), (740, 860)]):
            mid = ((540 + target_pt[0]) / 2, min(540, target_pt[1]) - 130)
            press.stroke_polyline([(540, 880), mid, target_pt], 9, {"yellow": 0.95, "pink.s": 0.7})
            press.fill_polygon(_circle_pts(target_pt[0], target_pt[1], 18 + 6 * math.sin(lt * 5 + i), 16), {"pink": 1.0}, knockout=True)
        return "EKSPANSI MANCANEGARA 1985–1987", "ARAB SAUDI • HONG KONG • MALAYSIA • TAIWAN"

    # ACT 7: Legacy Cup + Steam Spirals
    lt = t - 53.70
    # Cup body
    cup = [(330, 660), (750, 660), (710, 1020), (370, 1020)]
    press.fill_polygon(cup, {"pink": 0.95, "yellow.s": 0.3}, knockout=True)
    # Handle
    press.stroke_polyline(_circle_pts(755, 810, 85, 24), 22, {"yellow": 0.95})
    # Saucer
    press.fill_polygon([(250, 1020), (830, 1020), (770, 1070), (310, 1070)], {"yellow": 0.95}, knockout=True)
    # Rising aroma waves
    for ox in (440, 540, 640):
        aroma = [(ox + 26 * math.sin(y * 0.03 + lt * 4.0 + ox), y) for y in range(620, 320, -20)]
        press.stroke_polyline(aroma, 10, {"yellow.s": 0.85, "pink.s": 0.55})
    return "WARISAN HAMPIR SEABAD", "KOPI • ESPRESSO CANDY • RELAXA"


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for candidate in (
        "/System/Library/Fonts/Supplemental/Arial Black.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial Bold.ttf",
    ):
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def _overlay_text_and_captions(img: Image.Image, kicker: str, title: str, t: float) -> Image.Image:
    draw = ImageDraw.Draw(img)
    f_kicker = _load_font(28)
    f_title = _load_font(46)
    f_cap = _load_font(56)

    # Top header banner
    draw.rectangle([70, 95, 1010, 235], fill=(244, 238, 224))
    draw.text((540, 130), kicker, fill=(120, 53, 15), font=f_kicker, anchor="mm")
    draw.text((540, 190), title, fill=(16, 24, 52), font=f_title, anchor="mm")

    # Word-by-word kinetic captions
    current = WORD_CUES[0]
    for c in WORD_CUES:
        if c["t"] <= t:
            current = c
        else:
            break

    words = [w.upper() for w in current["words"]]
    active = current["active"]
    widths = [draw.textbbox((0, 0), w, font=f_cap)[2] for w in words]
    gap = 24
    total_w = sum(widths) + gap * (len(words) - 1)
    x = (1080 - total_w) / 2
    y = 1480
    for i, w in enumerate(words):
        col = (245, 196, 48) if i == active else (244, 238, 224)
        draw.text((x, y), w, fill=col, font=f_cap, stroke_width=6, stroke_fill=(10, 24, 58))
        x += widths[i] + gap
    return img


def render_kapal_api_riso(
    vo_wav: Path = Path("assets/projects/kopi-kapal-api/vo_mixed.wav"),
    out_dir: Path = Path("output/kopi-kapal-api-riso"),
    duration: float = 59.5,
    fps: int = 24,
) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    mp4_path = out_dir / "kapal_api_riso_1080x1920.mp4"
    sheet_path = out_dir / "kapal_api_riso_sheet.png"

    press = RisoPress(1080, 1920)
    total_frames = int(duration * fps)

    ff = subprocess.Popen(
        [
            "ffmpeg", "-y",
            "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(fps), "-i", "pipe:0",
            "-i", str(vo_wav),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(mp4_path),
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    sample_times = {4, 13, 22, 29, 39, 49, 57}
    samples: list[Image.Image] = []
    cached_img: Image.Image | None = None
    last_drawing = -1

    for f in range(total_frames):
        drawing_idx = f // 2  # Drawings on twos (12 unique drawings/sec)
        t_exact = f / fps
        if drawing_idx != last_drawing or cached_img is None:
            tq = drawing_idx / 12.0
            press.begin(drawing_idx)
            kicker, title = draw_kapal_api_frame(press, tq)
            base_img = press.composite()
            cached_img = _overlay_text_and_captions(base_img, kicker, title, t_exact)
            last_drawing = drawing_idx
            sec_floor = int(t_exact)
            if f % fps == 0 and sec_floor in sample_times:
                samples.append(cached_img.copy())
        assert ff.stdin is not None
        cached_img.save(ff.stdin, format="JPEG", quality=92)

    assert ff.stdin is not None
    ff.stdin.close()
    rc = ff.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg exited with code {rc}")

    sw, sh = 270, 480
    sheet = Image.new("RGB", (4 * sw, 2 * sh), (10, 24, 58))
    for i, im in enumerate(samples[:8]):
        sheet.paste(im.resize((sw, sh)), ((i % 4) * sw, (i // 4) * sh))
    sheet.save(sheet_path)
    return mp4_path, sheet_path


if __name__ == "__main__":
    mp4, sheet = render_kapal_api_riso()
    print(f"Rendered: {mp4}\nSheet: {sheet}")
