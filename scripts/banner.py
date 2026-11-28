"""Composite the banners: AI-generated art panel + official Factory lockup + type.

--layout readme   1600x640 README banner, saved at 2x (assets/banner.png)
--layout social   1280x640 GitHub social preview, saved at 1x (assets/social-preview.png)

Usage:
  uv run --with pillow python scripts/banner.py [--layout social] \
    --sans Geist-Medium.ttf --sans-regular Geist-Regular.ttf \
    --mono GeistMonoNerdFontMono-Medium.otf --mono-bold GeistMonoNerdFontMono-SemiBold.otf
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
S = 2  # always render at 2x
LAYOUTS = {
    "readme": dict(
        W=1600, H=640, scale_out=2, out="assets/banner.png", head_px=58, line_h=68,
        sub=["The Factory design language and Guild submitter, in one Droid install."],
        tags=["DESIGN LANGUAGE", "BRAND KIT", "TOKENS", "GUILD SUBMIT", "CLI"],
    ),
    # GitHub recommends 1280x640 and under 1 MB for social previews.
    "social": dict(
        W=1280, H=640, scale_out=1, out="assets/social-preview.png", head_px=50, line_h=60,
        sub=["The Factory design language and Guild", "submitter, in one Droid install."],
        tags=["DESIGN LANGUAGE", "BRAND KIT", "GUILD SUBMIT"],
    ),
}

BASE = (2, 2, 2)
TEXT = (238, 238, 238)
TEXT_2 = (140, 140, 140)
ORANGE = (238, 96, 24)


def mix(alpha):
    """White at `alpha` over #020202, as an opaque color."""
    return tuple(round(2 + (255 - 2) * alpha) for _ in range(3))


BORDER = mix(0.09)
BORDER_STRONG = mix(0.18)

ap = argparse.ArgumentParser()
ap.add_argument("--layout", choices=LAYOUTS, default="readme")
ap.add_argument("--art", default=str(ROOT / "assets/banner-art.png"))
ap.add_argument("--sans", required=True)
ap.add_argument("--sans-regular", required=True)
ap.add_argument("--mono", required=True)
ap.add_argument("--mono-bold", required=True)
ap.add_argument("--out")
args = ap.parse_args()
L = LAYOUTS[args.layout]
W, H = L["W"], L["H"]
SPLIT = W - H  # square art panel on the right


def font(path, px):
    return ImageFont.truetype(path, px * S)


def tracked(draw, xy, text, fnt, fill, tracking):
    """Draw text with letter spacing (px at 1x). Returns the end x at 2x."""
    x, y = xy[0] * S, xy[1] * S
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += fnt.getlength(ch) + tracking * S
    return x - tracking * S


def tracked_width(text, fnt, tracking):
    return sum(fnt.getlength(c) for c in text) + tracking * S * (len(text) - 1)


img = Image.new("RGB", (W * S, H * S), BASE)
d = ImageDraw.Draw(img)

# Remap the generated grayscale so black lands on #020202 and white on #EEEEEE,
# which also strips any stray chroma the model introduced.
art = Image.open(args.art).convert("L").resize((H * S, H * S), Image.LANCZOS)
art = art.point(lambda v: round(2 + v * 236 / 255))
img.paste(Image.merge("RGB", (art, art, art)), (SPLIT * S, 0))

d.rectangle([SPLIT * S, 0, SPLIT * S + S - 1, H * S], fill=BORDER)
d.rectangle([0, 128 * S, SPLIT * S, 128 * S + S - 1], fill=BORDER)

# Official lockup, scaled only. Clear space >= mark height.
LOGO_H, MX, MY = 32, 64, 48
logo = Image.open(ROOT / "skills/factory-design/assets/logos/factory-lockup-white.png").convert("RGBA")
lw = round(logo.width * LOGO_H * S / logo.height)
logo = logo.resize((lw, LOGO_H * S), Image.LANCZOS)
img.paste(logo, (MX * S, MY * S), logo)

mono_sm = font(args.mono, 12)
mono_eb = font(args.mono_bold, 14)

label = "COMMUNITY DROID PLUGIN"
lw_ = tracked_width(label, mono_sm, 1.6)
tracked(d, ((SPLIT - 64) - lw_ / S, MY + 9), label, mono_sm, TEXT_2, 1.6)

y = 196
x2 = tracked(d, (MX, y), "01", mono_eb, ORANGE, 1.6)
tracked(d, (x2 / S + 14, y), "FACTORY TOOLKIT", mono_eb, TEXT_2, 1.6)

head = font(args.sans, L["head_px"])
for i, line in enumerate(["Build like Factory.", "Ship it to the Guild."]):
    d.text((MX * S, (y + 36 + i * L["line_h"]) * S), line, font=head, fill=TEXT)

sub = font(args.sans_regular, 20)
for i, line in enumerate(L["sub"]):
    d.text((MX * S, (396 + i * 30) * S), line, font=sub, fill=TEXT_2)

x, ty, th, pad = MX, 520, 32, 14
for tag in L["tags"]:
    tw = tracked_width(tag, mono_sm, 1.2) / S
    box = [x * S, ty * S, (x + tw + 2 * pad) * S, (ty + th) * S]
    d.rounded_rectangle(box, radius=3 * S, outline=BORDER_STRONG, width=S, fill=BASE)
    tracked(d, (x + pad, ty + 9), tag, mono_sm, TEXT, 1.2)
    x += tw + 2 * pad + 10

if L["scale_out"] != S:
    img = img.resize((W * L["scale_out"], H * L["scale_out"]), Image.LANCZOS)
out = args.out or str(ROOT / L["out"])
img.save(out, optimize=True)
print(out, img.size)
