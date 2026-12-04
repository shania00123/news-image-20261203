import argparse
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (24, 28, 38)
PAPER = (247, 243, 234)
NAVY = (20, 38, 74)
RED = (178, 34, 52)
TEAL = (0, 112, 112)
GOLD = (214, 154, 32)
MUTED = (92, 98, 110)
CARD = (255, 252, 245)
LINE = (205, 198, 182)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_width, max_lines=None):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,;:") + "…"
    return lines


def text_block(draw, xy, text, fnt, fill, max_width, leading, max_lines=None, align="left"):
    x, y = xy
    for line in wrap(draw, text, fnt, max_width, max_lines):
        if align == "center":
            x = xy[0] + (max_width - draw.textlength(line, font=fnt)) / 2
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def pin(draw, cx, cy, number, color):
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=color, outline=(255, 255, 255), width=2)
    f = font(11, True)
    tw = draw.textlength(str(number), font=f)
    draw.text((cx - tw / 2, cy - 7), str(number), font=f, fill=(255, 255, 255))


def icon(draw, kind, box, color):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = x0 + w / 2, y0 + h / 2

    def X(f):
        return x0 + w * f

    def Y(f):
        return y0 + h * f

    if kind == "mall":
        draw.rectangle([X(0.16), Y(0.30), X(0.84), Y(0.90)], fill=(226, 232, 240), outline=color, width=3)
        for fx in (0.28, 0.42, 0.58, 0.72):
            draw.line([X(fx), Y(0.42), X(fx), Y(0.82)], fill=color, width=2)
        draw.line([X(0.22), Y(0.62), X(0.78), Y(0.62)], fill=color, width=2)
        draw.polygon([(cx, Y(0.04)), (X(0.55), Y(0.18)), (X(0.66), Y(0.15)), (X(0.57), Y(0.28)), (X(0.62), Y(0.40)), (cx, Y(0.31)), (X(0.38), Y(0.40)), (X(0.43), Y(0.28)), (X(0.34), Y(0.15)), (X(0.45), Y(0.18))], fill=RED)
    elif kind == "train":
        draw.rounded_rectangle([X(0.28), Y(0.14), X(0.72), Y(0.76)], radius=10, fill=(219, 234, 254), outline=color, width=3)
        draw.rectangle([X(0.36), Y(0.26), X(0.64), Y(0.48)], fill=color)
        draw.ellipse([X(0.36), Y(0.58), X(0.44), Y(0.68)], fill=GOLD)
        draw.ellipse([X(0.56), Y(0.58), X(0.64), Y(0.68)], fill=GOLD)
        draw.line([X(0.34), Y(0.76), X(0.20), Y(0.94)], fill=INK, width=3)
        draw.line([X(0.66), Y(0.76), X(0.80), Y(0.94)], fill=INK, width=3)
        draw.line([X(0.28), Y(0.86), X(0.72), Y(0.86)], fill=INK, width=2)
    elif kind == "parliament":
        draw.polygon([(X(0.10), Y(0.36)), (cx, Y(0.10)), (X(0.90), Y(0.36))], fill=color)
        draw.rectangle([X(0.14), Y(0.40), X(0.86), Y(0.84)], fill=(254, 243, 199), outline=color, width=3)
        for f in (0.26, 0.38, 0.50, 0.62, 0.74):
            draw.line([X(f), Y(0.48), X(f), Y(0.78)], fill=color, width=3)
        draw.line([X(0.08), Y(0.90), X(0.92), Y(0.90)], fill=INK, width=3)
    elif kind == "thermo":
        draw.rounded_rectangle([cx - 6, Y(0.08), cx + 6, Y(0.72)], radius=6, fill=(255, 255, 255), outline=color, width=3)
        draw.ellipse([cx - 11, Y(0.62), cx + 11, Y(0.96)], fill=RED)
        draw.rectangle([cx - 2, Y(0.30), cx + 2, Y(0.70)], fill=RED)
        draw.arc([X(0.08), Y(0.10), X(0.92), Y(0.92)], 200, 340, fill=GOLD, width=3)
    elif kind == "tanker":
        draw.polygon([(X(0.10), Y(0.62)), (X(0.90), Y(0.62)), (X(0.78), Y(0.86)), (X(0.22), Y(0.86))], fill=color)
        draw.rectangle([X(0.24), Y(0.38), X(0.76), Y(0.62)], fill=(226, 232, 240), outline=color, width=2)
        draw.line([X(0.06), Y(0.94), X(0.94), Y(0.94)], fill=TEAL, width=3)
        draw.polygon([(cx, Y(0.08)), (X(0.56), Y(0.24)), (X(0.66), Y(0.20)), (X(0.58), Y(0.34)), (cx, Y(0.28)), (X(0.42), Y(0.34)), (X(0.34), Y(0.20)), (X(0.44), Y(0.24))], fill=RED)
    elif kind == "craft":
        r = min(w, h) * 0.30
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(191, 219, 254), outline=color, width=3)
        draw.line([X(0.08), Y(0.78), X(0.92), Y(0.22)], fill=color, width=3)
        draw.polygon([(X(0.82), Y(0.12)), (X(0.96), Y(0.26)), (X(0.76), Y(0.30))], fill=GOLD)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=color)
    elif kind == "chip":
        s = min(w, h) * 0.34
        draw.rounded_rectangle([cx - s, cy - s, cx + s, cy + s], radius=5, fill=(220, 252, 231), outline=color, width=3)
        draw.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], outline=color, width=2)
        for f in (-0.22, -0.11, 0, 0.11, 0.22):
            draw.line([cx + w * f, cy - s - 7, cx + w * f, cy - s], fill=color, width=2)
            draw.line([cx + w * f, cy + s, cx + w * f, cy + s + 7], fill=color, width=2)
    elif kind == "flag":
        draw.line([X(0.34), Y(0.10), X(0.34), Y(0.92)], fill=INK, width=3)
        draw.polygon([(X(0.34), Y(0.12)), (X(0.82), Y(0.28)), (X(0.34), Y(0.44))], fill=color)
        draw.polygon([(X(0.14), Y(0.92)), (cx, Y(0.58)), (X(0.86), Y(0.92))], outline=color, width=3)
    elif kind == "bolt":
        draw.polygon([(X(0.58), Y(0.08)), (X(0.30), Y(0.56)), (X(0.48), Y(0.56)), (X(0.40), Y(0.92)), (X(0.72), Y(0.42)), (X(0.54), Y(0.42))], fill=GOLD, outline=color)
        draw.rectangle([X(0.12), Y(0.86), X(0.88), Y(0.94)], fill=color)
    elif kind == "sun":
        r = min(w, h) * 0.26
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=color, width=3)
        for a in range(0, 360, 45):
            draw.line([cx + r * 1.35 * math.cos(math.radians(a)), cy + r * 1.35 * math.sin(math.radians(a)), cx + r * 1.85 * math.cos(math.radians(a)), cy + r * 1.85 * math.sin(math.radians(a))], fill=color, width=3)
    elif kind == "ballot":
        draw.rectangle([X(0.16), Y(0.42), X(0.84), Y(0.90)], fill=(255, 255, 255), outline=color, width=3)
        draw.rectangle([X(0.30), Y(0.12), X(0.70), Y(0.50)], fill=(219, 234, 254), outline=color, width=2)
        draw.line([X(0.34), Y(0.66), X(0.46), Y(0.78), X(0.68), Y(0.54)], fill=TEAL, width=4)
    elif kind == "tower":
        draw.rectangle([cx - w * 0.14, Y(0.16), cx + w * 0.14, Y(0.92)], fill=(226, 232, 240), outline=color, width=3)
        for f in (0.34, 0.52, 0.70):
            draw.line([cx - w * 0.08, Y(f), cx + w * 0.08, Y(f)], fill=color, width=2)
        draw.line([X(0.08), Y(0.16), X(0.32), Y(0.42)], fill=RED, width=3)
        draw.ellipse([X(0.28), Y(0.38), X(0.40), Y(0.52)], fill=RED)
    elif kind == "chart":
        draw.line([X(0.14), Y(0.88), X(0.92), Y(0.88)], fill=INK, width=2)
        draw.line([X(0.14), Y(0.88), X(0.14), Y(0.14)], fill=INK, width=2)
        draw.line([(X(0.18), Y(0.30)), (X(0.42), Y(0.46)), (X(0.62), Y(0.38)), (X(0.86), Y(0.76))], fill=RED, width=4)
        draw.polygon([(X(0.86), Y(0.76)), (X(0.74), Y(0.74)), (X(0.82), Y(0.60))], fill=RED)
    elif kind == "boat":
        draw.polygon([(X(0.10), Y(0.66)), (X(0.90), Y(0.66)), (X(0.78), Y(0.88)), (X(0.22), Y(0.88))], fill=color)
        draw.line([cx, Y(0.14), cx, Y(0.66)], fill=INK, width=3)
        draw.polygon([(cx, Y(0.16)), (X(0.76), Y(0.64)), (cx, Y(0.64))], fill=(255, 255, 255), outline=color)
    else:
        r = min(w, h) * 0.32
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=4)


HEROES = [
    {"n": 1, "k": "UKRAINE · THU", "t": "Kyiv mall hit; toll rises", "b": "Thu mall strike kills 4; Kharkiv wounds 9; Wed toll reported Thu: 25.", "s": "BBC / Reuters", "i": "mall", "c": RED},
    {"n": 2, "k": "EAST ASIA · THU", "t": "Kim ends China state visit", "b": "Tianjin tour ends first state visit; Kim heads home by train.", "s": "Yonhap", "i": "train", "c": NAVY},
    {"n": 3, "k": "SOUTH ASIA · THU", "t": "India votes bigger Parliament", "b": "Upper house clears 850-seat cap, 33% women's quota; states must ratify.", "s": "Reuters", "i": "parliament", "c": TEAL},
]

CARDS = [
    {"n": 4, "k": "CLIMATE", "t": "El Niño record; Nov >2°C", "b": "WMO: strongest El Niño; Nov first >2°C month.", "i": "thermo", "c": RED},
    {"n": 5, "k": "ENERGY", "t": "Hormuz tanker claim", "b": "IRGC says mine sank tanker; unverified.", "i": "tanker", "c": NAVY},
    {"n": 6, "k": "SPACE", "t": "Clipper flies by Earth", "b": "20:14 UTC pass toward Jupiter/Europa.", "i": "craft", "c": TEAL},
    {"n": 7, "k": "TECH", "t": "Huang faces Senate", "b": "Nvidia chief pressed on China chips.", "i": "chip", "c": NAVY},
    {"n": 8, "k": "MIDDLE EAST", "t": "Gaza force eyes Rafah", "b": "Aim: 500 troops within 60 days.", "i": "flag", "c": TEAL},
    {"n": 9, "k": "AMERICAS", "t": "Haiti retakes key sites", "b": "Power plant, coast-guard HQ secured.", "i": "bolt", "c": GOLD},
    {"n": 10, "k": "OCEANIA", "t": "Australia 40°C heat", "b": "Heatwave, fire danger rise near Sydney.", "i": "sun", "c": RED},
    {"n": 11, "k": "ISRAEL", "t": "Eisenkot path reopens", "b": "Bennett allies split on coalition.", "i": "ballot", "c": NAVY},
    {"n": 12, "k": "GULF", "t": "Riyadh debris injures 4", "b": "Intercepted missile shrapnel hits tower.", "i": "tower", "c": RED},
    {"n": 13, "k": "MARKETS", "t": "Crypto slides 14%", "b": "Bitcoin falls; market under $2tn.", "i": "chart", "c": RED},
]

BRIEF = [
    "Germany summons Russian envoy",
    "Russia summons UK/French envoys",
    "Denmark–France nuclear intent",
    "Nobel chair denied 2nd term",
    "Vatican panel faults abuse care",
    "EU tightens Russian visas",
    "Syrian officers killed in Saudi",
    "Sanaa strikes kill 2",
    "Israel–India trade talks resume",
    "India sends medicines to Lebanon",
    "China orbital-weapon report",
    "Anthropic plans India AI lab",
    "Sri Lanka arrests 17 fishermen",
    "Kospi +3.1%, Taiex +1.8%",
    "Trump urges lower rates",
    "$31bn tariff-refund lawsuit",
    "Brazil pledges airline aid",
    "Ramaphosa: ball in DA court",
    "Cameroon deficit widens",
    "Billionaires pass 3,000",
    "EU accuses Meta on scam ads",
    "NY bars Kalshi under-21 bets",
    "Senate backs Epstein release",
]

SPORT = [
    "Chess: Sindarov leads Gukesh 4.5–2.5 after draw",
    "Squash: Abhay Singh stuns Makin in Hong Kong",
    "Boxing: Indian women take World Cup silvers",
]

RIVAL_HEROES = [
    {"n": 1, "k": "UKRAINE", "t": "Kyiv counts 24 dead", "b": "Ukraine reports 24 killed as strikes dominate the day.", "s": "Reuters", "i": "mall", "c": RED},
    {"n": 2, "k": "EAST ASIA", "t": "Kim wraps up Beijing visit", "b": "Kim finishes China tour and returns home.", "s": "Yonhap", "i": "train", "c": NAVY},
    {"n": 3, "k": "AFRICA", "t": "224 dead off Mauritania", "b": "Migrant boat toll reaches 224 feared dead.", "s": "AP", "i": "boat", "c": TEAL},
]


def draw_card(draw, box, item, hero=False):
    x0, y0, x1, y1 = box
    rounded(draw, box, 10, CARD, LINE, 2)
    draw.rectangle([x0, y0, x1, y0 + 8], fill=item["c"])
    pin(draw, x0 + 22, y0 + 27, item["n"], item["c"])
    draw.text((x0 + 42, y0 + 18), item["k"], font=font(12 if hero else 10, True), fill=item["c"])
    if hero:
        icon_box = [x0 + 14, y0 + 42, x1 - 14, y0 + 96]
        rounded(draw, icon_box, 8, (238, 242, 247), None)
        icon(draw, item["i"], icon_box, item["c"])
        src = item["s"] + " · Thu"
        draw.text((x1 - 14 - draw.textlength(src, font=font(11, True)), y0 + 19), src, font=font(11, True), fill=item["c"])
        ty = text_block(draw, (x0 + 14, y0 + 104), item["t"], font(24, True), INK, x1 - x0 - 28, 27, 2)
        text_block(draw, (x0 + 14, ty + 3), item["b"], font(15, False), MUTED, x1 - x0 - 28, 19, 3)
    else:
        icon_box = [x1 - 62, y0 + 14, x1 - 12, y0 + 50]
        rounded(draw, icon_box, 7, (238, 242, 247), None)
        icon(draw, item["i"], icon_box, item["c"])
        ty = text_block(draw, (x0 + 12, y0 + 48), item["t"], font(16, True), INK, x1 - x0 - 24, 19, 2)
        text_block(draw, (x0 + 12, ty + 3), item["b"], font(12, False), MUTED, x1 - x0 - 24, 15, 3)


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    rounded(draw, box, 10, (226, 238, 248), LINE, 2)
    draw.text((x0 + 14, y0 + 10), "WHERE THE 13 CARDS HAPPENED", font=font(13, True), fill=NAVY)
    # Simplified continent blobs.
    land = (151, 196, 154)
    draw.polygon([(x0 + 30, y0 + 58), (x0 + 110, y0 + 45), (x0 + 135, y0 + 88), (x0 + 95, y0 + 112), (x0 + 45, y0 + 100)], fill=land)
    draw.polygon([(x0 + 105, y0 + 118), (x0 + 140, y0 + 122), (x0 + 125, y0 + 160), (x0 + 100, y0 + 150)], fill=land)
    draw.polygon([(x0 + 170, y0 + 54), (x0 + 235, y0 + 45), (x0 + 250, y0 + 80), (x0 + 205, y0 + 92), (x0 + 175, y0 + 80)], fill=land)
    draw.polygon([(x0 + 190, y0 + 96), (x0 + 245, y0 + 100), (x0 + 235, y0 + 152), (x0 + 195, y0 + 140)], fill=land)
    draw.polygon([(x0 + 250, y0 + 50), (x0 + 335, y0 + 45), (x0 + 350, y0 + 92), (x0 + 300, y0 + 116), (x0 + 260, y0 + 88)], fill=land)
    draw.polygon([(x0 + 305, y0 + 140), (x0 + 350, y0 + 145), (x0 + 345, y0 + 164), (x0 + 310, y0 + 160)], fill=land)
    pins = {
        1: (x0 + 225, y0 + 66), 2: (x0 + 315, y0 + 74), 3: (x0 + 285, y0 + 102),
        4: (x0 + 160, y0 + 150), 5: (x0 + 272, y0 + 90), 6: (x0 + 340, y0 + 52),
        7: (x0 + 78, y0 + 74), 8: (x0 + 226, y0 + 98), 9: (x0 + 118, y0 + 114),
        10: (x0 + 330, y0 + 152), 11: (x0 + 240, y0 + 80), 12: (x0 + 258, y0 + 110),
        13: (x0 + 150, y0 + 58),
    }
    for n, (px, py) in pins.items():
        pin(draw, px, py, n, RED if n in (1, 4, 10, 12, 13) else NAVY)
    draw.text((x0 + 14, y1 - 28), "Pins match card numbers. Scenes are drawn, not photos.", font=font(11, False), fill=MUTED)


def render(variant, out_path):
    heroes = RIVAL_HEROES if variant == "rival" else HEROES
    brief = BRIEF[:18] if variant == "rival" else BRIEF
    sport = SPORT[:2] if variant == "rival" else SPORT
    total = 3 + len(CARDS) + len(brief) + len(sport)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 10, H - 10], outline=INK, width=3)
    d.text((34, 20), "THE WORLD IN ONE DAY", font=font(19, True), fill=RED)
    d.text((742, 20), "ONE IMAGE · ONE DAY", font=font(15, True), fill=MUTED)
    title = "THURSDAY 3 DECEMBER 2026"
    tf = font(50, True)
    d.text(((W - d.textlength(title, font=tf)) / 2, 44), title, font=tf, fill=INK)
    sub = f"{total} dated stories · 12 regions/fields · every counted story happened or was first reported Thu"
    sf = font(15, True)
    d.text(((W - d.textlength(sub, font=sf)) / 2, 100), sub, font=sf, fill=NAVY)

    stats = [("4", "Kyiv mall dead Thu"), ("25", "Wed toll reported Thu"), ("850", "India seat cap"), ("2.05°C", "November"), ("20:14", "Clipper UTC"), ("−14%", "Bitcoin")]
    if variant == "rival":
        stats = [("24", "Kyiv dead"), ("224", "Mauritania"), ("2.05°C", "November"), ("20:14", "Clipper UTC"), ("355", "stories?"), ("4.5–2.5", "chess")]
    d.rectangle([28, 122, W - 28, 164], fill=NAVY)
    sw = (W - 56) / len(stats)
    for i, (num, label) in enumerate(stats):
        x = 28 + i * sw
        nf = font(24, True)
        d.text((x + (sw - d.textlength(num, font=nf)) / 2, 127), num, font=nf, fill=(255, 255, 255))
        lf = font(11, True)
        d.text((x + (sw - d.textlength(label, font=lf)) / 2, 152), label, font=lf, fill=(191, 219, 254))

    hero_y0, hero_y1 = 172, 394
    hero_w = (W - 56 - 16) / 3
    for i, item in enumerate(heroes):
        x0 = 28 + i * (hero_w + 8)
        draw_card(d, [x0, hero_y0, x0 + hero_w, hero_y1], item, hero=True)

    card_y0, card_y1 = 402, 690
    cols, rows = 5, 2
    cw = (W - 56 - (cols - 1) * 8) / cols
    ch = (card_y1 - card_y0 - 8) / rows
    for idx, item in enumerate(CARDS):
        r, c = divmod(idx, cols)
        x0 = 28 + c * (cw + 8)
        y0 = card_y0 + r * (ch + 8)
        draw_card(d, [x0, y0, x0 + cw, y0 + ch], item, hero=False)

    draw_map(d, [28, 698, 404, 884])
    bx0, by0, bx1, by1 = 414, 698, W - 28, 884
    rounded(d, [bx0, by0, bx1, by1], 10, CARD, LINE, 2)
    d.text((bx0 + 14, by0 + 9), f"ALSO ON THURSDAY — {len(brief)} MORE", font=font(15, True), fill=RED)
    col_w = (bx1 - bx0 - 36) / 2
    per_col = math.ceil(len(brief) / 2)
    for i, line in enumerate(brief):
        col = 0 if i < per_col else 1
        row = i if col == 0 else i - per_col
        x = bx0 + 14 + col * (col_w + 8)
        y = by0 + 34 + row * 12
        d.text((x, y), f"{14 + i}", font=font(10, True), fill=RED)
        d.text((x + 24, y), line, font=font(11, False), fill=INK)

    d.rectangle([28, 892, W - 28, 930], fill=(255, 251, 235), outline=LINE, width=2)
    d.text((40, 902), "SPORT", font=font(14, True), fill=TEAL)
    sport_w = (W - 56 - 84) / 3
    for j, line in enumerate(sport):
        x = 112 + j * sport_w
        text_block(d, (x, 899), f"{37 + j} {line}", font(12, True), INK, sport_w - 10, 14, 2)

    d.rectangle([28, 938, W - 28, 1006], fill=(254, 226, 226), outline=RED, width=2)
    d.text((40, 946), "DATE CHECK — NOT COUNTED AS 3 DECEMBER:", font=font(15, True), fill=RED)
    if variant == "rival":
        check = "Some big stories from earlier in the week are summarised above."
    else:
        check = "Buffett died 1 Dec · UN Lebanon report 1 Dec · Mauritania 224 toll reached 1–2 Dec · Nepal declaration 2 Dec · Texas crash Wed"
    text_block(d, (40, 968), check, font(14, True), INK, W - 80, 17, 2)
    img.save(out_path, optimize=True)
    return out_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--variant", choices=["candidate", "rival"], default="candidate")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    out = args.out or os.path.join(here, "poster.png" if args.variant == "candidate" else "rival.png")
    render(args.variant, out)
    print(out)


if __name__ == "__main__":
    main()
