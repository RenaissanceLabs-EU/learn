#!/usr/bin/env python3
"""Render a 2x SSAA 1200x630 Open Graph social card for Berzelius Status and sync HTML meta tags.

Reads `berzelius/status.json`, renders `berzelius/og.png` (2400x1260 downsampled with LANCZOS),
and updates the `<!-- OG:START --> ... <!-- OG:END -->` block inside `berzelius/index.html`
so social media platforms (X, Slack, LinkedIn, Discord, iMessage, Bluesky) always show a
fresh, cache-busted preview card matching the current Berzelius status.
"""
from __future__ import annotations

import argparse
import html as html_lib
import json
from pathlib import Path
import re
import sys
import textwrap
from typing import Any

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_URL = "https://learn.renaissancelabs.eu/berzelius/"

PALETTES = {
    "operational": {
        "label": "OPERATIONAL",
        "short": "Operational",
        "accent": (16, 185, 129),       # emerald-500
        "accent_bright": (52, 211, 153),
        "pill_bg": (9, 54, 42),
        "pill_border": (16, 185, 129),
        "glow": (16, 185, 129, 72),
        "glow2": (56, 189, 248, 38),
        "theme_color": "#07131a",
    },
    "degraded": {
        "label": "DEGRADED / MAINTENANCE",
        "short": "Degraded",
        "accent": (245, 158, 11),       # amber-500
        "accent_bright": (251, 191, 36),
        "pill_bg": (64, 42, 10),
        "pill_border": (245, 158, 11),
        "glow": (245, 158, 11, 74),
        "glow2": (234, 88, 12, 38),
        "theme_color": "#141008",
    },
    "down": {
        "label": "DOWN / TEMPORARILY CLOSED",
        "short": "Temporarily Closed",
        "accent": (239, 68, 68),        # red-500
        "accent_bright": (248, 113, 113),
        "pill_bg": (69, 17, 22),
        "pill_border": (239, 68, 68),
        "glow": (239, 68, 68, 82),
        "glow2": (249, 115, 22, 36),
        "theme_color": "#150a0e",
    },
    "unknown": {
        "label": "STATUS UNKNOWN",
        "short": "Status Unknown",
        "accent": (148, 163, 184),
        "accent_bright": (203, 213, 225),
        "pill_bg": (30, 41, 59),
        "pill_border": (148, 163, 184),
        "glow": (100, 116, 139, 60),
        "glow2": (59, 130, 246, 36),
        "theme_color": "#0b1120",
    },
}

SERIF_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf",
]
SANS_BOLD_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
SANS_REG_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]
MONO_CANDIDATES = [
    "/System/Library/Fonts/Menlo.ttc",
    "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
]


def load_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for p in candidates:
        if Path(p).exists():
            try:
                return ImageFont.truetype(p, size=size)
            except Exception:
                continue
    return ImageFont.load_default()


def draw_radial_glow(base: Image.Image, cx: int, cy: int, radius: int, rgba: tuple[int, int, int, int]) -> None:
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    d.ellipse((cx - radius, cy - radius, cx + radius, cy + radius), fill=rgba)
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=int(radius * 0.45)))
    base.alpha_composite(overlay)


def draw_gpu_matrix(base: Image.Image, accent: tuple[int, int, int], status: str) -> None:
    """Draw a subtle architectural GPU cluster rack matrix on the right edge."""
    overlay = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    cols, rows = 9, 10
    cell = 58
    start_x = 1780
    start_y = 220
    for r in range(rows):
        for c in range(cols):
            x = start_x + c * cell
            y = start_y + r * cell
            # Soft vignette fade toward left and bottom
            fade_x = (c + 1) / cols
            fade_y = 1.0 - abs(r - 4.2) / 6.2
            strength = max(0.0, fade_x * max(0.2, fade_y))
            is_lit = ((r * 7 + c * 3) % 5 == 0) or (status == "operational" and (r + c) % 3 == 0)
            if is_lit:
                alpha = int(120 * strength)
                d.rounded_rectangle((x, y, x + 36, y + 36), radius=8, fill=(*accent, alpha))
                d.rounded_rectangle((x, y, x + 36, y + 36), radius=8, outline=(*accent, min(200, alpha + 55)), width=2)
            else:
                alpha = int(42 * strength)
                d.rounded_rectangle(
                    (x, y, x + 36, y + 36),
                    radius=8,
                    fill=(148, 163, 184, int(18 * strength)),
                    outline=(148, 163, 184, alpha),
                    width=2,
                )
    base.alpha_composite(overlay)


def render_og_image(data: dict[str, Any], out_path: Path, mark_path: Path | None = None) -> None:
    W, H = 2400, 1260  # 2x supersampling -> 1200x630
    status = str(data.get("status", "unknown")).lower()
    pal = PALETTES.get(status, PALETTES["unknown"])

    # Deep Nordic midnight vertical gradient
    img = Image.new("RGBA", (W, H), (7, 11, 20, 255))
    bg = ImageDraw.Draw(img)
    top_rgb = (8, 13, 25)
    bot_rgb = (13, 21, 39)
    for y in range(H):
        t = y / (H - 1)
        r = int(top_rgb[0] + (bot_rgb[0] - top_rgb[0]) * t)
        g = int(top_rgb[1] + (bot_rgb[1] - top_rgb[1]) * t)
        b = int(top_rgb[2] + (bot_rgb[2] - top_rgb[2]) * t)
        bg.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Subtle ambient radial aurora glows
    draw_radial_glow(img, 360, 260, 520, pal["glow"])
    draw_radial_glow(img, 2050, 960, 540, pal["glow2"])

    # Subtle GPU cluster rack pattern on right
    draw_gpu_matrix(img, pal["accent"], status)

    # Translucent UI shapes drawn on an alpha-composited overlay for true frosted glass
    ui_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ud = ImageDraw.Draw(ui_layer)
    ud.rounded_rectangle((44, 44, W - 44, H - 44), radius=36, outline=(255, 255, 255, 28), width=2)

    # Fonts (2x sizes)
    f_brand = load_font(SANS_BOLD_CANDIDATES, 32)
    f_kicker = load_font(MONO_CANDIDATES, 28)
    f_pill = load_font(SANS_BOLD_CANDIDATES, 30)
    f_title = load_font(SERIF_CANDIDATES, 96)
    f_sub = load_font(SANS_REG_CANDIDATES, 38)
    f_card_lbl = load_font(SANS_BOLD_CANDIDATES, 32)
    f_card_sub = load_font(SANS_REG_CANDIDATES, 26)
    f_card_badge = load_font(SANS_BOLD_CANDIDATES, 24)
    f_footer = load_font(MONO_CANDIDATES, 26)

    # Top bar: Brand mark + title on left, NSC/NAISS badge on right
    pad_x = 124
    top_y = 110
    text_x = pad_x
    if mark_path and mark_path.exists():
        try:
            mark = Image.open(mark_path).convert("RGBA")
            mark.thumbnail((60, 60), Image.Resampling.LANCZOS)
            img.alpha_composite(mark, (pad_x, top_y - 8))
            text_x = pad_x + 78
        except Exception:
            pass

    right_pill = "NSC / NAISS  ·  PUBLIC-ONLY"
    rbox = ud.textbbox((0, 0), right_pill, font=f_kicker)
    rw = rbox[2] - rbox[0]
    rh = rbox[3] - rbox[1]
    rx1 = W - pad_x - rw - 48
    ry1 = top_y - 6
    ud.rounded_rectangle((rx1, ry1, W - pad_x, ry1 + rh + 32), radius=999, fill=(255, 255, 255, 18), outline=(255, 255, 255, 52), width=2)

    # Live status pill with glowing beacon dot
    pill_y = 248
    pill_txt = pal["label"]
    pbox = ud.textbbox((0, 0), pill_txt, font=f_pill)
    pw = pbox[2] - pbox[0]
    ph = pbox[3] - pbox[1]
    pill_w = pw + 104
    pill_h = ph + 38
    ud.rounded_rectangle(
        (pad_x, pill_y, pad_x + pill_w, pill_y + pill_h),
        radius=999,
        fill=(*pal["pill_bg"], 215),
        outline=(*pal["pill_border"], 195),
        width=3,
    )
    dot_cx = pad_x + 42
    dot_cy = pill_y + pill_h // 2
    ud.ellipse((dot_cx - 18, dot_cy - 18, dot_cx + 18, dot_cy + 18), fill=(*pal["accent"], 85))
    ud.ellipse((dot_cx - 10, dot_cy - 10, dot_cx + 10, dot_cy + 10), fill=(*pal["accent_bright"], 255))

    # Partition glass cards (Ampere & Hopper) shapes
    parts = data.get("partitions") or {}
    amp_part = parts.get("ampere") or {}
    hop_part = parts.get("hopper") or {}

    def _part_sub(base: str, part: dict[str, Any]) -> str:
        if isinstance(part.get("ssh_reachable"), int) and isinstance(part.get("ssh_total"), int):
            return f"{base} · SSH {part['ssh_reachable']}/{part['ssh_total']}"
        return base

    def _part_badge(part: dict[str, Any], cpal: dict[str, Any]) -> str:
        if part.get("nsc_status") == "down" and (part.get("ssh_reachable") or 0) > 0:
            return "SSH REACHABLE"
        return cpal["short"].upper()

    card_specs = [
        ("Berzelius Ampere", _part_sub("NVIDIA A100", amp_part), amp_part.get("status", status), amp_part),
        ("Berzelius Hopper", _part_sub("NVIDIA H100", hop_part), hop_part.get("status", status), hop_part),
    ]
    card_y = 858
    card_w = 740
    card_h = 174
    card_gap = 40
    card_layouts = []
    for idx, (cname, csub, cst, cpart) in enumerate(card_specs):
        cx1 = pad_x + idx * (card_w + card_gap)
        cpal = PALETTES.get(str(cst).lower(), PALETTES["unknown"])
        ud.rounded_rectangle(
            (cx1, card_y, cx1 + card_w, card_y + card_h),
            radius=24,
            fill=(15, 23, 42, 185),
            outline=(255, 255, 255, 42),
            width=2,
        )
        ud.rounded_rectangle((cx1 + 22, card_y + 34, cx1 + 32, card_y + card_h - 34), radius=6, fill=(*cpal["accent"], 255))
        btxt = _part_badge(cpart, cpal)
        bbox = ud.textbbox((0, 0), btxt, font=f_card_badge)
        bw = bbox[2] - bbox[0]
        bh = bbox[3] - bbox[1]
        bx2 = cx1 + card_w - 30
        bx1 = bx2 - bw - 44
        by1 = card_y + (card_h - (bh + 28)) // 2
        ud.rounded_rectangle(
            (bx1, by1, bx2, by1 + bh + 28),
            radius=999,
            fill=(*cpal["pill_bg"], 215),
            outline=(*cpal["pill_border"], 175),
            width=2,
        )
        card_layouts.append((cx1, cname, csub, cpal, btxt, bx1, by1))

    # Footer separator hairline
    foot_y = 1106
    ud.line([(pad_x, foot_y - 26), (W - pad_x, foot_y - 26)], fill=(255, 255, 255, 32), width=2)

    img.alpha_composite(ui_layer)

    # Crisp typography pass on composited image
    d = ImageDraw.Draw(img)
    d.text((text_x, top_y + 4), "RENAISSANCE LABS  ·  BERZELIUS STATUS", font=f_brand, fill=(203, 213, 225, 235))
    d.text((rx1 + 24, ry1 + 14), right_pill, font=f_kicker, fill=(186, 200, 218, 240))
    d.text((pad_x + 70, pill_y + 16), pill_txt, font=f_pill, fill=(*pal["accent_bright"], 255))

    # Hero headline
    headline = str(data.get("headline") or "Berzelius Cluster Status").strip()
    if status == "operational" and len(headline) > 46:
        headline = "All Berzelius systems operational"
    hl_lines = textwrap.wrap(headline, width=30)[:2]
    cur_y = 374
    for line in hl_lines:
        d.text((pad_x, cur_y), line, font=f_title, fill=(248, 250, 252, 255))
        cur_y += 116

    # Subtitle (prefer status_note when present, keeping first sentence crisp if too long)
    alerts = data.get("active_alerts") or []
    status_note = str(data.get("status_note") or "").strip()
    if status_note:
        if len(status_note) > 125 and ". " in status_note:
            first_sent = status_note.split(". ")[0].strip()
            sub_text = (first_sent.rstrip(".") + ".") if 35 <= len(first_sent) <= 125 else status_note
        else:
            sub_text = status_note
    elif alerts and alerts[0].get("details"):
        raw_sub = str(alerts[0]["details"]).strip()
        first_sent = raw_sub.split(". ")[0].strip()
        if 35 <= len(first_sent) <= 135:
            sub_text = first_sent.rstrip(".") + "."
        else:
            sub_text = raw_sub
    elif status == "operational":
        sub_text = "No active Berzelius outages or login restrictions reported on nsc.liu.se/systemstatus."
    else:
        sub_text = "Live operational status and maintenance tracker for Sweden's national AI supercomputer."
    sub_lines = textwrap.wrap(sub_text, width=64)[:2]
    if len(sub_lines) == 2 and len(" ".join(sub_lines)) < len(sub_text) - 2:
        sub_lines[1] = sub_lines[1].rstrip(" .,;") + "…"
    cur_y += 18
    for line in sub_lines:
        d.text((pad_x, cur_y), line, font=f_sub, fill=(186, 200, 218, 235))
        cur_y += 54

    for cx1, cname, csub, cpal, btxt, bx1, by1 in card_layouts:
        d.text((cx1 + 56, card_y + 40), cname, font=f_card_lbl, fill=(241, 245, 249, 255))
        d.text((cx1 + 56, card_y + 92), csub, font=f_card_sub, fill=(148, 163, 184, 235))
        d.text((bx1 + 22, by1 + 12), btxt, font=f_card_badge, fill=(*cpal["accent_bright"], 255))

    d.text((pad_x, foot_y), "learn.renaissancelabs.eu/berzelius", font=f_footer, fill=(148, 163, 184, 235))

    checked_raw = str(data.get("checked_at") or "").replace("T", " ").replace("Z", " UTC")
    right_foot = f"Checked {checked_raw}" if checked_raw else "Updated automatically from nsc.liu.se"
    rfbox = d.textbbox((0, 0), right_foot, font=f_footer)
    d.text((W - pad_x - (rfbox[2] - rfbox[0]), foot_y), right_foot, font=f_footer, fill=(148, 163, 184, 210))

    # Downsample 2x -> 1200x630
    final_img = img.convert("RGB").resize((1200, 630), Image.Resampling.LANCZOS)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    final_img.save(out_path, format="PNG", optimize=True)


def sync_html_og_meta(data: dict[str, Any], html_path: Path) -> bool:
    """Update the <!-- OG:START --> ... <!-- OG:END --> block inside index.html."""
    if not html_path.exists():
        return False
    src = html_path.read_text(encoding="utf-8")
    pattern = re.compile(r"<!-- OG:START -->.*?<!-- OG:END -->", re.DOTALL)
    if not pattern.search(src):
        return False

    status = str(data.get("status", "unknown")).lower()
    pal = PALETTES.get(status, PALETTES["unknown"])
    headline = str(data.get("headline") or "Berzelius Operational Status").strip()
    parts = data.get("partitions") or {}
    amp_st = PALETTES.get(str((parts.get("ampere") or {}).get("status", status)).lower(), PALETTES["unknown"])["short"]
    hop_st = PALETTES.get(str((parts.get("hopper") or {}).get("status", status)).lower(), PALETTES["unknown"])["short"]

    status_note = str(data.get("status_note") or "").strip()
    og_title = f"Berzelius Status: {pal['short']} · NSC / NAISS"
    if status_note:
        og_desc = status_note
    elif status == "operational":
        og_desc = f"All systems operational (Ampere: {amp_st}, Hopper: {hop_st}). Public-only live status tracker sourced from nsc.liu.se."
    else:
        og_desc = f"{headline} (Ampere: {amp_st}, Hopper: {hop_st}). Live public status sourced from nsc.liu.se."

    ver = re.sub(r"[^0-9]", "", str(data.get("checked_at") or ""))[:12] or "1"
    og_img = f"{BASE_URL}og.png?v={ver}"
    og_alt = f"Berzelius Status card showing {pal['short']} — {headline}"

    block = "\n".join(
        [
            "<!-- OG:START -->",
            f'  <meta name="description" content="{html_lib.escape(og_desc, quote=True)}" />',
            f'  <link rel="canonical" href="{BASE_URL}" />',
            '  <meta property="og:site_name" content="Renaissance Labs · Learn" />',
            '  <meta property="og:type" content="website" />',
            f'  <meta property="og:url" content="{BASE_URL}" />',
            f'  <meta property="og:title" content="{html_lib.escape(og_title, quote=True)}" />',
            f'  <meta property="og:description" content="{html_lib.escape(og_desc, quote=True)}" />',
            f'  <meta property="og:image" content="{og_img}" />',
            f'  <meta property="og:image:secure_url" content="{og_img}" />',
            '  <meta property="og:image:type" content="image/png" />',
            '  <meta property="og:image:width" content="1200" />',
            '  <meta property="og:image:height" content="630" />',
            f'  <meta property="og:image:alt" content="{html_lib.escape(og_alt, quote=True)}" />',
            '  <meta name="twitter:card" content="summary_large_image" />',
            f'  <meta name="twitter:title" content="{html_lib.escape(og_title, quote=True)}" />',
            f'  <meta name="twitter:description" content="{html_lib.escape(og_desc, quote=True)}" />',
            f'  <meta name="twitter:image" content="{og_img}" />',
            f'  <meta name="twitter:image:alt" content="{html_lib.escape(og_alt, quote=True)}" />',
            f'  <meta name="theme-color" content="{pal["theme_color"]}" />',
            "  <!-- OG:END -->",
        ]
    )
    updated = pattern.sub(lambda _: block, src, count=1)
    if updated != src:
        html_path.write_text(updated, encoding="utf-8")
        return True
    return False


def main() -> int:
    ap = argparse.ArgumentParser(description="Render Berzelius OG social card and sync index.html meta tags.")
    ap.add_argument("--status", type=Path, default=Path("berzelius/status.json"))
    ap.add_argument("--out", type=Path, default=Path("berzelius/og.png"))
    ap.add_argument("--html", type=Path, default=Path("berzelius/index.html"))
    ap.add_argument("--mark", type=Path, default=Path("assets/mark.png"))
    args = ap.parse_args()

    data = json.loads(args.status.read_text(encoding="utf-8"))
    render_og_image(data, args.out, mark_path=args.mark if args.mark.exists() else None)
    html_changed = sync_html_og_meta(data, args.html)
    print(f"[berzelius-og] Rendered {args.out} (status={data.get('status')}, html_meta_updated={html_changed})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
