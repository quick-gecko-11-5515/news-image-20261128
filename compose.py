#!/usr/bin/env python3
"""Compose the 1024x1024 front page for 'The World Today' (28 November 2026)."""

from __future__ import annotations

import io
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "entry.png"

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SERIF_REG = str(FONT_DIR / "DejaVuSerif.ttf")
SANS_BOLD = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SANS_REG = str(FONT_DIR / "DejaVuSans.ttf")

W, H = 1024, 1024
MARGIN = 32
CONTENT_W = W - 2 * MARGIN  # 960

# Dark editorial palette
BG = (12, 15, 20)
CARD_BG = (20, 25, 34)
STRIP_BG = (18, 23, 32)
BORDER = (43, 52, 66)
DIVIDER = (38, 47, 60)
GOLD = (218, 174, 74)
GOLD_SOFT = (182, 144, 62)
WHITE = (246, 244, 238)
BODY = (206, 212, 222)
MUTED = (168, 176, 190)

MAX_PNG_BYTES = 1_048_576


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size=size)


def fit_cover(
    img: Image.Image,
    target_w: int,
    target_h: int,
    anchor_x: float = 0.5,
    anchor_y: float = 0.5,
    contrast: float = 1.04,
    color: float = 1.02,
    jpeg_quality: int | None = None,
) -> Image.Image:
    """Resize and crop an image to fill (target_w, target_h) with controlled anchor."""
    src = img.convert("RGB")
    sw, sh = src.size
    target_ratio = target_w / target_h
    src_ratio = sw / sh

    if src_ratio > target_ratio:
        crop_h = sh
        crop_w = int(round(sh * target_ratio))
        left = int(round((sw - crop_w) * anchor_x))
        top = 0
    else:
        crop_w = sw
        crop_h = int(round(sw / target_ratio))
        left = 0
        top = int(round((sh - crop_h) * anchor_y))

    left = max(0, min(left, sw - crop_w))
    top = max(0, min(top, sh - crop_h))
    cropped = src.crop((left, top, left + crop_w, top + crop_h))
    resized = cropped.resize((target_w, target_h), Image.Resampling.LANCZOS)

    if contrast != 1.0:
        resized = ImageEnhance.Contrast(resized).enhance(contrast)
    if color != 1.0:
        resized = ImageEnhance.Color(resized).enhance(color)

    if jpeg_quality is not None:
        buf = io.BytesIO()
        resized.save(buf, format="JPEG", quality=jpeg_quality, optimize=True, subsampling=2)
        buf.seek(0)
        resized = Image.open(buf).convert("RGB")
        resized.load()

    return resized


def draw_tracked_centered(
    draw: ImageDraw.ImageDraw,
    text: str,
    y: int,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int],
    tracking: float = 0.0,
    center_x: int = W // 2,
) -> float:
    """Draw horizontally centered text with custom letter-spacing."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total_w = sum(widths) + tracking * max(0, len(text) - 1)
    x = center_x - total_w / 2.0
    for ch, cw in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += cw + tracking
    return total_w


def wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Word-wrap text to fit within max_width pixels."""
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        candidate = word if not cur else f"{cur} {word}"
        if draw.textlength(candidate, font=font) <= max_width:
            cur = candidate
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(
    draw: ImageDraw.ImageDraw,
    text: str,
    x: int,
    y: int,
    font: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int],
    max_width: int,
    line_step: int,
) -> int:
    """Draw wrapped text and return the y coordinate after the final line."""
    lines = wrap_text(draw, text, font, max_width)
    cy = y
    for line in lines:
        draw.text((x, cy), line, font=font, fill=fill)
        cy += line_step
    return cy


def fit_single_line_font(
    draw: ImageDraw.ImageDraw,
    text: str,
    font_path: str,
    max_width: int,
    start_size: int,
    min_size: int = 16,
) -> ImageFont.FreeTypeFont:
    """Pick the largest font size up to start_size that fits text on one line."""
    for size in range(start_size, min_size - 1, -1):
        font = load_font(font_path, size)
        if draw.textlength(text, font=font) <= max_width:
            return font
    return load_font(font_path, min_size)


def render_page(photo_jpeg_quality: int | None = None) -> Image.Image:
    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)

    # --- MASTHEAD (y = 14..84) ---
    draw.rectangle((MARGIN, 14, W - MARGIN, 16), fill=GOLD)
    draw.line((MARGIN, 20, W - MARGIN, 20), fill=BORDER, width=1)

    masthead_font = load_font(SERIF_BOLD, 36)
    draw_tracked_centered(draw, "THE WORLD TODAY", 24, masthead_font, WHITE, tracking=3.0)

    date_font = load_font(SANS_BOLD, 13)
    date_text = "SATURDAY 28 NOVEMBER 2026"
    date_w = draw_tracked_centered(draw, date_text, 65, date_font, GOLD, tracking=2.6)
    # Flanking hairline rules around date line
    rule_y = 73
    gap = 18
    left_end = int(W / 2 - date_w / 2 - gap)
    right_start = int(W / 2 + date_w / 2 + gap)
    if left_end > MARGIN:
        draw.line((MARGIN, rule_y, left_end, rule_y), fill=BORDER, width=1)
    if right_start < W - MARGIN:
        draw.line((right_start, rule_y, W - MARGIN, rule_y), fill=BORDER, width=1)

    draw.line((MARGIN, 87, W - MARGIN, 87), fill=DIVIDER, width=1)

    # --- HERO SECTION (y = 95..535) ---
    hero_y = 95
    hero_h = 334
    with Image.open(ASSETS / "hero-kunar.jpg") as im:
        hero_img = fit_cover(
            im,
            CONTENT_W,
            hero_h,
            anchor_x=0.5,
            anchor_y=0.69,
            contrast=1.06,
            color=1.0,
            jpeg_quality=photo_jpeg_quality,
        )
    canvas.paste(hero_img, (MARGIN, hero_y))
    draw.rectangle((MARGIN, hero_y, MARGIN + CONTENT_W - 1, hero_y + hero_h - 1), outline=BORDER, width=1)

    # Hero kicker
    kicker_y = hero_y + hero_h + 10
    kicker_font = load_font(SANS_BOLD, 12)
    draw.rectangle((MARGIN, kicker_y + 2, MARGIN + 4, kicker_y + 13), fill=GOLD)
    draw.text((MARGIN + 11, kicker_y), "KUNAR · SATURDAY MORNING", font=kicker_font, fill=GOLD)

    # Hero headline
    hero_headline = "BLAST BESIDE AFGHAN SCHOOL KILLS 10 CHILDREN"
    hero_hl_font = fit_single_line_font(draw, hero_headline, SERIF_BOLD, CONTENT_W, 31, 20)
    hl_y = kicker_y + 18
    draw.text((MARGIN, hl_y), hero_headline, font=hero_hl_font, fill=WHITE)

    # Hero subline
    hero_sub = (
        "An explosion at a mining-explosives depot beside a primary and middle school in "
        "Asadabad, Kunar, at 10 a.m. on Saturday killed 10 people — most of them children — "
        "and wounded 110; officials blame negligence at the depot."
    )
    sub_font = load_font(SANS_REG, 15)
    sub_y = hl_y + 40
    draw_wrapped(draw, hero_sub, MARGIN, sub_y, sub_font, BODY, CONTENT_W, line_step=20)

    # Section divider
    draw.line((MARGIN, 540, W - MARGIN, 540), fill=DIVIDER, width=1)

    # --- TWO SIDE PANELS (y = 549..898) ---
    panel_top = 549
    panel_h = 349
    gutter = 20
    panel_w = (CONTENT_W - gutter) // 2  # 470
    pad = 10
    inner_w = panel_w - 2 * pad  # 450
    photo_h = 174

    panels = [
        {
            "x": MARGIN,
            "img": ASSETS / "panel-myanmar.jpg",
            "anchor_x": 0.5,
            "anchor_y": 0.48,
            "kicker": "MOE BYE · SHAN STATE",
            "headline": "MYANMAR JETS BOMB WEDDING — AT LEAST 30 KILLED",
            "body": (
                "A military airstrike hit a wedding in Moe Bye on Saturday afternoon, "
                "killing about 20 people — 21 by one aid group's count, including five "
                "children, with more than 40 wounded; a second strike on Mrauk-U town "
                "on Saturday evening killed about 10 more."
            ),
        },
        {
            "x": MARGIN + panel_w + gutter,
            "img": ASSETS / "panel-taiwan.jpg",
            "anchor_x": 0.5,
            "anchor_y": 0.48,
            "kicker": "TAIPEI · ELECTION DAY",
            "headline": "TAIWAN VOTES YES TO NUCLEAR POWER AS KMT HOLDS TAIPEI",
            "body": (
                "Voters backed bringing nuclear power back — about 62% yes, 7.4 million "
                "votes — and split the local elections: the KMT kept Taipei and 12 of 22 "
                "mayoral posts while the DPP rose to nine, taking Taichung; China sent "
                "33 warplanes and eight warships around the island."
            ),
        },
    ]

    p_kicker_font = load_font(SANS_BOLD, 11)
    p_hl_font = load_font(SERIF_BOLD, 16)
    p_body_font = load_font(SANS_REG, 13)

    for p in panels:
        px = p["x"]
        draw.rectangle((px, panel_top, px + panel_w - 1, panel_top + panel_h - 1), fill=CARD_BG, outline=BORDER, width=1)
        # Subtle gold top cap inside card
        draw.rectangle((px, panel_top, px + panel_w - 1, panel_top + 2), fill=GOLD_SOFT)

        with Image.open(p["img"]) as im:
            p_img = fit_cover(
                im,
                inner_w,
                photo_h,
                anchor_x=p["anchor_x"],
                anchor_y=p["anchor_y"],
                contrast=1.05,
                color=1.02,
                jpeg_quality=photo_jpeg_quality,
            )
        img_x = px + pad
        img_y = panel_top + pad
        canvas.paste(p_img, (img_x, img_y))
        draw.rectangle((img_x, img_y, img_x + inner_w - 1, img_y + photo_h - 1), outline=BORDER, width=1)

        ky = img_y + photo_h + 9
        draw.text((img_x, ky), p["kicker"], font=p_kicker_font, fill=GOLD)

        hy = ky + 16
        after_hl = draw_wrapped(draw, p["headline"], img_x, hy, p_hl_font, WHITE, inner_w, line_step=20)

        by = after_hl + 5
        draw_wrapped(draw, p["body"], img_x, by, p_body_font, BODY, inner_w, line_step=17)

    # --- BRIEFS STRIP (y = 908..972) ---
    briefs_top = 908
    briefs_h = 64
    draw.rectangle((MARGIN, briefs_top, W - MARGIN - 1, briefs_top + briefs_h - 1), fill=STRIP_BG, outline=BORDER, width=1)
    draw.rectangle((MARGIN, briefs_top, MARGIN + 5, briefs_top + briefs_h - 1), fill=GOLD)

    brief_tag_font = load_font(SANS_BOLD, 11)
    brief_text_font = load_font(SANS_BOLD, 13)
    draw.text((MARGIN + 18, briefs_top + 25), "BRIEFS", font=brief_tag_font, fill=GOLD)
    draw.line((MARGIN + 78, briefs_top + 11, MARGIN + 78, briefs_top + briefs_h - 11), fill=BORDER, width=1)

    brief_items = [
        ("CHESS:", "GUKESH–SINDAROV FOURTH DRAW, 2–2"),
        ("UKRAINE:", "RUSSIA CLAIMS RECORD 1,246 DRONES DOWNED; 10 KILLED"),
    ]
    bx = MARGIN + 94
    for idx, (prefix, rest) in enumerate(brief_items):
        ry = briefs_top + 11 + idx * 24
        draw.rectangle((bx, ry + 5, bx + 5, ry + 10), fill=GOLD)
        pw = draw.textlength(prefix + " ", font=brief_text_font)
        draw.text((bx + 14, ry), prefix, font=brief_text_font, fill=GOLD)
        draw.text((bx + 14 + pw, ry), rest, font=brief_text_font, fill=WHITE)

    # --- FOOTER LINE (y = 982..1012) ---
    draw.line((MARGIN, 982, W - MARGIN, 982), fill=DIVIDER, width=1)
    footer_font_bold = load_font(SANS_BOLD, 12)
    footer_font_reg = load_font(SANS_REG, 12)

    f1_prefix = "GAZA:"
    f1_rest = " 1 KILLED, 5 WOUNDED SATURDAY AS TRUCE VIOLATIONS CONTINUE"
    f2_prefix = "PONGKOR"
    f2_rest = " SEARCH ENDS — 13 DEAD, 14 STILL MISSING"

    fy = 991
    f1_pw = draw.textlength(f1_prefix, font=footer_font_bold)
    f1_rw = draw.textlength(f1_rest, font=footer_font_reg)
    f1_total = f1_pw + f1_rw

    f2_pw = draw.textlength(f2_prefix, font=footer_font_bold)
    f2_rw = draw.textlength(f2_rest, font=footer_font_reg)
    f2_total = f2_pw + f2_rw

    # Left-align Gaza, right-align Pongkor, with a subtle centered gold separator in the gap
    draw.text((MARGIN, fy), f1_prefix, font=footer_font_bold, fill=GOLD_SOFT)
    draw.text((MARGIN + f1_pw, fy), f1_rest, font=footer_font_reg, fill=MUTED)

    f2_x = W - MARGIN - f2_total
    draw.text((f2_x, fy), f2_prefix, font=footer_font_bold, fill=GOLD_SOFT)
    draw.text((f2_x + f2_pw, fy), f2_rest, font=footer_font_reg, fill=MUTED)

    mid_x = int((MARGIN + f1_total + f2_x) / 2)
    draw.line((mid_x, fy + 1, mid_x, fy + 12), fill=BORDER, width=1)

    return canvas


def main() -> None:
    # Try lossless photos first; if PNG exceeds 1 MiB, step down photo JPEG quality deterministically
    qualities: list[int | None] = [None, 90, 84, 78, 72, 66]
    chosen_bytes: bytes | None = None
    chosen_q: int | None = None

    for q in qualities:
        img = render_page(photo_jpeg_quality=q)
        buf = io.BytesIO()
        img.save(buf, format="PNG", optimize=True, compress_level=9)
        data = buf.getvalue()
        if len(data) < MAX_PNG_BYTES:
            chosen_bytes = data
            chosen_q = q
            break

    if chosen_bytes is None:
        raise RuntimeError("Could not compress entry.png below 1 MiB")

    OUTPUT.write_bytes(chosen_bytes)
    print(f"Wrote {OUTPUT} ({len(chosen_bytes):,} bytes, photo_jpeg_quality={chosen_q})")


if __name__ == "__main__":
    main()
