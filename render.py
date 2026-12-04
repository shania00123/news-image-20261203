import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (24, 32, 46)
PAPER = (247, 243, 234)
NAVY = (20, 38, 74)
RED = (178, 34, 52)
TEAL = (0, 112, 112)
GOLD = (214, 154, 32)
MUTED = (92, 98, 110)
CARD = (255, 252, 245)
LINE = (205, 198, 182)
SKY = (226, 232, 240)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def sans(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif(size, bold=True):
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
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
        tx = x
        if align == "center":
            tx = x + (max_width - draw.textlength(line, font=fnt)) / 2
        draw.text((tx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def pin(draw, cx, cy, number, color):
    draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=color,
                 outline=(255, 255, 255), width=2)
    f = sans(11, True)
    tw = draw.textlength(str(number), font=f)
    draw.text((cx - tw / 2, cy - 7), str(number), font=f, fill=(255, 255, 255))


def scene(draw, kind, box, color, small=False):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0

    def X(f):
        return x0 + w * f

    def Y(f):
        return y0 + h * f

    if kind == "mall":
        draw.rectangle([X(0.02), Y(0.04), X(0.98), Y(0.96)], fill=(232, 238, 246))
        draw.rectangle([X(0.10), Y(0.38), X(0.90), Y(0.92)], fill=SKY, outline=color, width=3)
        for fx in (0.20, 0.32, 0.44, 0.56, 0.68, 0.80):
            draw.line([X(fx), Y(0.38), X(fx), Y(0.92)], fill=color, width=2)
        draw.line([X(0.10), Y(0.65), X(0.90), Y(0.65)], fill=color, width=2)
        for wx, wy in ((0.24, 0.48), (0.38, 0.48), (0.66, 0.48), (0.24, 0.74), (0.70, 0.74)):
            draw.rectangle([X(wx), Y(wy), X(wx + 0.07), Y(wy + 0.12)], fill=(250, 214, 120))
        draw.polygon([(X(0.52), Y(0.10)), (X(0.78), Y(0.30)), (X(0.60), Y(0.34)),
                      (X(0.40), Y(0.22))], fill=RED)
        draw.line([X(0.60), Y(0.34), X(0.64), Y(0.55)], fill=RED, width=3)
        for sx, sy, sr in ((0.58, 0.30, 0.05), (0.64, 0.40, 0.07), (0.68, 0.52, 0.09)):
            draw.ellipse([X(sx - sr), Y(sy - sr * 0.7), X(sx + sr), Y(sy + sr * 0.7)],
                         fill=(120, 128, 140))
        for sx, sy in ((0.30, 0.50), (0.70, 0.48), (0.48, 0.78)):
            draw.line([X(sx) - 5, Y(sy) - 5, X(sx) + 5, Y(sy) + 5], fill=RED, width=3)
            draw.line([X(sx) - 5, Y(sy) + 5, X(sx) + 5, Y(sy) - 5], fill=RED, width=3)
    elif kind == "thermo":
        import math
        scx, scy, sr = X(0.78), Y(0.30), min(w, h) * 0.24
        draw.ellipse([scx - sr, scy - sr, scx + sr, scy + sr], fill=GOLD, outline=color, width=3)
        for ang in range(0, 360, 45):
            dx, dy = math.cos(math.radians(ang)) * sr * 1.5, math.sin(math.radians(ang)) * sr * 1.5
            draw.line([scx + dx * 0.72, scy + dy * 0.72, scx + dx, scy + dy], fill=GOLD, width=3)
        draw.rounded_rectangle([X(0.20), Y(0.10), X(0.34), Y(0.72)], radius=8,
                               fill=(255, 255, 255), outline=color, width=3)
        draw.rectangle([X(0.245), Y(0.30), X(0.295), Y(0.72)], fill=RED)
        draw.ellipse([X(0.16), Y(0.66), X(0.38), Y(0.96)], fill=RED, outline=color, width=3)
        pts = [(X(0.44 + 0.05 * i), Y(0.84 - 0.06 * (i % 2))) for i in range(10)]
        draw.line(pts, fill=TEAL, width=4)
        draw.text((X(0.40), Y(0.52)), "+2.05°C", font=sans(17, True), fill=RED)
        draw.text((X(0.44), Y(0.10)), "EL NIÑO", font=sans(11, True), fill=TEAL)
    elif kind == "parliament":
        draw.polygon([(X(0.08), Y(0.42)), (X(0.50), Y(0.14)), (X(0.92), Y(0.42))],
                     fill=color)
        draw.rectangle([X(0.14), Y(0.46), X(0.86), Y(0.90)], fill=SKY, outline=color, width=3)
        for fx in (0.24, 0.36, 0.48, 0.60, 0.72):
            draw.line([X(fx), Y(0.50), X(fx), Y(0.86)], fill=color, width=3)
        draw.rectangle([X(0.08), Y(0.88), X(0.92), Y(0.94)], fill=color)
        draw.line([X(0.50), Y(0.02), X(0.50), Y(0.14)], fill=color, width=2)
        draw.polygon([(X(0.50), Y(0.02)), (X(0.62), Y(0.06)), (X(0.50), Y(0.10))], fill=(240, 140, 40))
        draw.ellipse([X(0.44), Y(0.02), X(0.56), Y(0.18)], fill=GOLD, outline=color, width=2)
    elif kind == "train":
        draw.rounded_rectangle([X(0.08), Y(0.34), X(0.92), Y(0.70)], radius=10,
                               fill=SKY, outline=color, width=3)
        for fx in (0.18, 0.30, 0.42, 0.54, 0.66, 0.78):
            draw.rectangle([X(fx), Y(0.42), X(fx + 0.07), Y(0.56)], fill=color)
        draw.line([X(0.04), Y(0.80), X(0.96), Y(0.80)], fill=color, width=3)
        for fx in (0.16, 0.30, 0.44, 0.58, 0.72, 0.86):
            draw.line([X(fx), Y(0.74), X(fx), Y(0.86)], fill=color, width=2)
        label = "TIANJIN→HOME" if small else "TIANJIN → HOME"
        lf = sans(7 if small else 11, True)
        draw.text((X(0.5) - draw.textlength(label, font=lf) / 2, Y(0.12)), label,
                  font=lf, fill=color)
    elif kind == "tanker":
        draw.polygon([(X(0.10), Y(0.58)), (X(0.90), Y(0.58)), (X(0.80), Y(0.84)),
                      (X(0.20), Y(0.84))], fill=color)
        draw.rectangle([X(0.22), Y(0.40), X(0.44), Y(0.58)], fill=SKY, outline=color, width=2)
        draw.rectangle([X(0.66), Y(0.30), X(0.76), Y(0.58)], fill=RED)
        pts = [(X(0.06 + 0.09 * i), Y(0.92 - 0.04 * (i % 2))) for i in range(11)]
        draw.line(pts, fill=TEAL, width=3)
        draw.text((X(0.46), Y(0.10)), "" if small else "MINE?", font=sans(13, True), fill=RED)
    elif kind == "clipper":
        draw.ellipse([X(0.30), Y(0.22), X(0.70), Y(0.82)], outline=TEAL, width=3)
        draw.ellipse([X(0.40), Y(0.34), X(0.60), Y(0.70)], fill=SKY, outline=TEAL, width=2)
        draw.arc([X(0.06), Y(0.06), X(0.94), Y(0.98)], start=200, end=340, fill=color, width=3)
        draw.rectangle([X(0.76), Y(0.10), X(0.84), Y(0.18)], fill=GOLD, outline=color, width=2)
        draw.line([X(0.80), Y(0.18), X(0.80), Y(0.30)], fill=color, width=2)
        draw.text((X(0.08), Y(0.78)), "" if small else "20:14 UTC", font=sans(12, True), fill=color)
    elif kind == "chip":
        draw.rectangle([X(0.30), Y(0.22), X(0.70), Y(0.78)], fill=SKY, outline=color, width=3)
        draw.rectangle([X(0.42), Y(0.36), X(0.58), Y(0.64)], fill=color)
        for f in (0.38, 0.50, 0.62):
            draw.line([X(f), Y(0.10), X(f), Y(0.22)], fill=color, width=3)
            draw.line([X(f), Y(0.78), X(f), Y(0.90)], fill=color, width=3)
            draw.line([X(0.18), Y(f), X(0.30), Y(f)], fill=color, width=3)
            draw.line([X(0.70), Y(f), X(0.82), Y(f)], fill=color, width=3)
    elif kind == "tent":
        draw.polygon([(X(0.12), Y(0.86)), (X(0.50), Y(0.22)), (X(0.88), Y(0.86))],
                     fill=SKY, outline=color, width=3)
        draw.polygon([(X(0.42), Y(0.86)), (X(0.50), Y(0.52)), (X(0.58), Y(0.86))], fill=color)
        draw.line([X(0.50), Y(0.22), X(0.50), Y(0.08)], fill=color, width=3)
        draw.polygon([(X(0.50), Y(0.08)), (X(0.68), Y(0.13)), (X(0.50), Y(0.18))], fill=RED)
    elif kind == "bolt":
        draw.polygon([(X(0.56), Y(0.06)), (X(0.28), Y(0.54)), (X(0.46), Y(0.54)),
                      (X(0.40), Y(0.94)), (X(0.72), Y(0.42)), (X(0.52), Y(0.42))],
                     fill=GOLD, outline=color, width=2)
    elif kind == "sun":
        draw.ellipse([X(0.32), Y(0.24), X(0.68), Y(0.76)], fill=GOLD, outline=color, width=3)
        import math
        cx, cy = X(0.50), Y(0.50)
        for ang in range(0, 360, 45):
            dx, dy = math.cos(math.radians(ang)) * w * 0.30, math.sin(math.radians(ang)) * h * 0.42
            draw.line([cx + dx * 0.62, cy + dy * 0.62, cx + dx, cy + dy], fill=GOLD, width=4)
        draw.text((X(0.36), Y(0.82)), "" if small else "40°C", font=sans(13, True), fill=RED)
    elif kind == "ballot":
        draw.rectangle([X(0.22), Y(0.34), X(0.78), Y(0.88)], fill=SKY, outline=color, width=3)
        draw.line([X(0.22), Y(0.52), X(0.78), Y(0.52)], fill=color, width=2)
        draw.polygon([(X(0.38), Y(0.10)), (X(0.62), Y(0.10)), (X(0.58), Y(0.40)),
                      (X(0.42), Y(0.40))], fill=(255, 255, 255), outline=color, width=2)
        draw.line([X(0.44), Y(0.22), X(0.50), Y(0.30), X(0.60), Y(0.14)], fill=TEAL, width=4)
    elif kind == "missile":
        draw.rectangle([X(0.30), Y(0.30), X(0.52), Y(0.92)], fill=SKY, outline=color, width=3)
        for fy in (0.44, 0.58, 0.72):
            draw.line([X(0.30), Y(fy), X(0.52), Y(fy)], fill=color, width=2)
        draw.polygon([(X(0.62), Y(0.10)), (X(0.82), Y(0.30)), (X(0.66), Y(0.34)),
                      (X(0.48), Y(0.22))], fill=RED)
        draw.line([X(0.66), Y(0.34), X(0.56), Y(0.52)], fill=RED, width=3)
        for sx, sy in ((0.40, 0.50), (0.44, 0.78)):
            draw.line([X(sx) - 4, Y(sy) - 4, X(sx) + 4, Y(sy) + 4], fill=RED, width=3)
            draw.line([X(sx) - 4, Y(sy) + 4, X(sx) + 4, Y(sy) - 4], fill=RED, width=3)
    elif kind == "chart":
        draw.line([X(0.14), Y(0.12), X(0.14), Y(0.88), X(0.90), Y(0.88)], fill=color, width=3)
        pts = [(X(0.18), Y(0.30)), (X(0.36), Y(0.42)), (X(0.52), Y(0.36)),
               (X(0.68), Y(0.58)), (X(0.86), Y(0.78))]
        draw.line(pts, fill=RED, width=4)
        draw.polygon([(X(0.86), Y(0.78)), (X(0.76), Y(0.76)), (X(0.84), Y(0.66))], fill=RED)
        draw.text((X(0.44), Y(0.10)), "" if small else "−14%", font=sans(14, True), fill=RED)


HEROES = [
    (1, "UKRAINE · THU", "BBC / Reuters", "CONFIRMED", "mall", RED,
     "Kyiv mall struck; Kharkiv hit",
     "Thu mall strike kills 4; Kharkiv strike wounds 9.",
     "Why it matters: the war's toll rose again on Thu."),
    (2, "CLIMATE · THU", "WMO", "OFFICIAL", "thermo", RED,
     "El Niño record; Nov past 2°C",
     "WMO: strongest El Niño on record; Nov first >2°C month.",
     "Why it matters: a climate first, confirmed Thu."),
    (3, "SOUTH ASIA · THU", "Reuters", "CONFIRMED", "parliament", TEAL,
     "India votes bigger Parliament",
     "Upper house clears 850-seat cap, 33% women's quota; states must ratify.",
     "Why it matters: India's house could grow by half."),
]

CARDS = [
    (4, "EAST ASIA", "Yonhap", "REPORTED", "train", NAVY,
     "Kim ends China visit",
     "Why: first state visit ends; Kim heads home."),
    (5, "ENERGY", "IRGC", "CLAIM", "tanker", NAVY,
     "Hormuz tanker claim",
     "Why: IRGC says mine sank tanker; unverified."),
    (6, "SPACE", "NASA", "OFFICIAL", "clipper", TEAL,
     "Clipper flies by Earth",
     "Why: 20:14 UTC pass slingshots it to Jupiter."),
    (7, "TECH", "Reuters", "REPORTED", "chip", NAVY,
     "Huang faces Senate",
     "Why: Nvidia chief pressed on China chips."),
    (8, "MIDDLE EAST", "Commander", "REPORTED", "tent", TEAL,
     "Gaza force eyes Rafah",
     "Why: aim is 500 troops there within 60 days."),
    (9, "AMERICAS", "Reuters", "REPORTED", "bolt", GOLD,
     "Haiti retakes key sites",
     "Why: power plant and coast-guard HQ secured."),
    (10, "OCEANIA", "BOM", "OFFICIAL", "sun", GOLD,
     "Australia 40°C heat",
     "Why: heatwave lifts fire danger near Sydney."),
    (11, "ISRAEL", "Reuters", "REPORTED", "ballot", NAVY,
     "Eisenkot path reopens",
     "Why: Bennett allies split; coalition math shifts."),
    (12, "GULF", "Reports", "REPORTED", "missile", RED,
     "Riyadh debris injures 4",
     "Why: intercepted missile shrapnel hits a tower."),
    (13, "MARKETS", "Reuters", "CONFIRMED", "chart", RED,
     "Crypto slides 14%",
     "Why: Bitcoin falls; market drops under $2tn."),
]

BRIEFS = [
    "Germany summons Russian envoy",
    "Russia summons UK, French envoys",
    "Denmark–France nuclear intent",
    "Norway denies Nobel chair 2nd term",
    "Vatican panel faults abuse care",
    "EU tightens Russian visa curbs",
    "Syrian officers killed in Saudi",
    "Sanaa strikes kill 2",
    "Israel–India trade talks resume",
    "India sends medicines to Lebanon",
    "China orbital-weapon report",
    "Anthropic plans India AI lab",
    "Sri Lanka arrests 17 fishermen",
    "Kospi +3.1%, Taiex +1.8%",
    "Trump urges lower US rates",
    "$31bn tariff-refund lawsuit",
    "Brazil pledges $540m airline aid",
    "Ramaphosa: ball in DA's court",
    "Cameroon projects wider deficit",
    "Billionaires pass 3,000: UBS",
    "EU accuses Meta on scam ads",
    "NY court bars Kalshi under-21 bets",
    "Senate backs Epstein release",
]

SPORT = [
    (37, "Chess: Sindarov leads Gukesh 4.5–2.5 after draw"),
    (38, "Squash: Abhay Singh stuns Joel Makin in Hong Kong"),
    (39, "Boxing: Indian women take World Cup final silvers"),
]

REGION_INDEX = [
    ("EUROPE", "1 Kyiv"),
    ("EAST / SOUTH ASIA", "3 India · 4 Kim"),
    ("MIDDLE EAST / GULF", "5 Hormuz · 8 Gaza · 11 Israel · 12 Riyadh"),
    ("AMERICAS", "7 Nvidia · 9 Haiti · 13 Markets"),
    ("GLOBAL / SPACE", "2 Climate · 6 Clipper"),
    ("OCEANIA", "10 Australia heat"),
]

STATS = [
    ("4", "Kyiv mall dead Thu"),
    ("9", "Kharkiv wounded Thu"),
    ("2.05°C", "November"),
    ("850", "India seat cap"),
    ("20:14", "Clipper UTC"),
    ("−14%", "Bitcoin"),
]

# Rough continent outlines in map-box fractions, pins numbered as the cards.
LAND = [
    [(0.03, 0.30), (0.10, 0.14), (0.22, 0.10), (0.28, 0.22), (0.24, 0.38),
     (0.17, 0.44), (0.12, 0.52), (0.06, 0.44)],
    [(0.16, 0.56), (0.24, 0.54), (0.28, 0.66), (0.24, 0.84), (0.19, 0.90),
     (0.16, 0.72)],
    [(0.44, 0.20), (0.52, 0.12), (0.58, 0.20), (0.54, 0.32), (0.46, 0.34),
     (0.43, 0.26)],
    [(0.45, 0.40), (0.55, 0.38), (0.60, 0.52), (0.55, 0.72), (0.49, 0.76),
     (0.44, 0.58)],
    [(0.58, 0.14), (0.76, 0.08), (0.92, 0.16), (0.90, 0.34), (0.78, 0.42),
     (0.70, 0.34), (0.62, 0.30), (0.58, 0.24)],
    [(0.66, 0.40), (0.74, 0.42), (0.72, 0.56), (0.67, 0.50)],
    [(0.80, 0.58), (0.90, 0.56), (0.93, 0.70), (0.84, 0.76), (0.79, 0.66)],
]

PINS = {
    1: (0.565, 0.20), 2: (0.34, 0.58), 3: (0.695, 0.47), 4: (0.835, 0.30),
    5: (0.655, 0.34), 6: (0.50, 0.06), 7: (0.15, 0.30), 8: (0.545, 0.40),
    9: (0.185, 0.50), 10: (0.86, 0.66), 11: (0.585, 0.29), 12: (0.63, 0.47),
    13: (0.20, 0.24),
}


def draw_map(draw, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    draw.rectangle(box, fill=(238, 241, 246), outline=LINE, width=1)
    for poly in LAND:
        pts = [(x0 + fx * w, y0 + fy * h) for fx, fy in poly]
        draw.polygon(pts, fill=(214, 222, 205), outline=(150, 160, 140), width=1)
    for number, (fx, fy) in PINS.items():
        pin(draw, x0 + fx * w, y0 + fy * h, number, RED if number <= 3 else NAVY)


def status_color(status):
    return {"CONFIRMED": TEAL, "OFFICIAL": NAVY, "REPORTED": MUTED,
            "CLAIM": RED}[status]


def hero_card(draw, box, hero):
    number, kicker, source, status, kind, color, head, sub, why = hero
    x0, y0, x1, y1 = box
    rounded(draw, box, 10, CARD, LINE, 1)
    draw.rectangle([x0, y0, x1, y0 + 5], fill=color)
    pin(draw, x0 + 20, y0 + 22, number, color)
    draw.text((x0 + 38, y0 + 13), kicker, font=sans(13, True), fill=color)
    src = f"{source} · Thu"
    draw.text((x1 - 12 - draw.textlength(src, font=sans(11)), y0 + 14), src,
              font=sans(11), fill=MUTED)
    scene(draw, kind, [x0 + 14, y0 + 36, x1 - 14, y0 + 88], color)
    y = text_block(draw, (x0 + 14, y0 + 94), head, serif(23), INK, x1 - x0 - 28, 27, 2)
    y = text_block(draw, (x0 + 14, y + 2), sub, sans(13), MUTED, x1 - x0 - 28, 16, 2)
    text_block(draw, (x0 + 14, y + 2), why, sans(12, True), NAVY, x1 - x0 - 28, 15, 2)
    draw.text((x0 + 14, y1 - 19), status, font=sans(11, True), fill=status_color(status))


def small_card(draw, box, card):
    number, kicker, source, status, kind, color, head, why = card
    x0, y0, x1, y1 = box
    rounded(draw, box, 8, CARD, LINE, 1)
    draw.rectangle([x0, y0, x1, y0 + 4], fill=color)
    pin(draw, x0 + 16, y0 + 18, number, color)
    draw.text((x0 + 32, y0 + 10), kicker, font=sans(11, True), fill=color)
    scene(draw, kind, [x1 - 64, y0 + 22, x1 - 6, y0 + 60], color, small=True)
    y = text_block(draw, (x0 + 10, y0 + 30), head, serif(15), INK, x1 - x0 - 80, 18, 3)
    text_block(draw, (x0 + 10, y + 2), why, sans(11), MUTED, x1 - x0 - 20, 13, 2)
    foot = f"{source} · Thu · {status}"
    draw.text((x0 + 10, y1 - 16), foot, font=sans(9, True), fill=status_color(status))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    margin = 24

    draw.text((margin, 16), "THE WORLD IN ONE DAY", font=sans(16, True), fill=RED)
    right = "ONE IMAGE · ONE DAY"
    draw.text((W - margin - draw.textlength(right, font=sans(14, True)), 18), right,
              font=sans(14, True), fill=MUTED)
    text_block(draw, (margin, 38), "Thursday 3 December 2026", serif(52), INK,
               W - 2 * margin, 58, 1, "center")
    text_block(draw, (margin, 100),
               "39 dated stories · 13 drawn scenes · 23 in brief + sport · every counted story happened or was first reported Thu",
               sans(15, True), NAVY, W - 2 * margin, 18, 1, "center")

    strip_y = 126
    draw.rectangle([margin, strip_y, W - margin, strip_y + 50], fill=NAVY)
    cell_w = (W - 2 * margin) / len(STATS)
    for i, (value, label) in enumerate(STATS):
        cx = margin + i * cell_w
        text_block(draw, (cx, strip_y + 4), value, sans(21, True), (255, 255, 255),
                   cell_w, 24, 1, "center")
        text_block(draw, (cx, strip_y + 30), label, sans(11), (200, 212, 232),
                   cell_w, 13, 1, "center")

    hero_y = 188
    hero_w = (W - 2 * margin - 20) / 3
    for i, hero in enumerate(HEROES):
        x = margin + i * (hero_w + 10)
        hero_card(draw, [x, hero_y, x + hero_w, hero_y + 238], hero)

    card_y = 434
    card_w = (W - 2 * margin - 32) / 5
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 5)
        x = margin + col * (card_w + 8)
        y = card_y + row * 134
        small_card(draw, [x, y, x + card_w, y + 126], card)

    low_y = 702
    rounded(draw, [margin, low_y, margin + 420, low_y + 190], 8, CARD, LINE, 1)
    draw.text((margin + 12, low_y + 8), "13 CARDS BY REGION", font=sans(13, True), fill=NAVY)
    ry = low_y + 32
    for region, items in REGION_INDEX:
        draw.text((margin + 12, ry), region, font=sans(10, True), fill=RED)
        draw.text((margin + 150, ry), items, font=sans(11), fill=INK)
        ry += 20
    text_block(draw, (margin + 12, ry + 4),
               "Thu: Kyiv → Nov 2°C → India vote → Clipper 20:14. Numbers match the 13 cards.",
               sans(10), MUTED, 396, 13, 2)

    bx = margin + 436
    draw.text((bx, low_y), "ALSO ON THURSDAY — 23 MORE", font=sans(13, True), fill=RED)
    col_w = (W - margin - bx - 8) / 2
    for i, brief in enumerate(BRIEFS):
        col, row = divmod(i, 12)
        x = bx + col * (col_w + 8)
        y = low_y + 22 + row * 14
        draw.text((x, y), f"{14 + i}", font=sans(10, True), fill=RED)
        text_block(draw, (x + 20, y), brief, sans(10), INK, col_w - 20, 12, 1)

    sport_y = low_y + 196
    draw.text((margin, sport_y), "SPORT", font=sans(11, True), fill=TEAL)
    sx = margin + 52
    for number, text in SPORT:
        label = f"{number} {text}"
        draw.text((sx, sport_y), label, font=sans(10), fill=INK)
        sx += draw.textlength(label, font=sans(10)) + 18

    foot_y = 922
    rounded(draw, [margin, foot_y, W - margin, foot_y + 78], 8, (255, 244, 230), RED, 1)
    draw.text((margin + 12, foot_y + 8), "DATE CHECK — NOT COUNTED AS 3 DECEMBER:",
              font=sans(12, True), fill=RED)
    text_block(draw, (margin + 12, foot_y + 28),
               "Buffett died 1 Dec · UN Lebanon report 1 Dec · Mauritania toll reached 1–2 Dec · "
               "Nepal declaration 2 Dec · Wed Kyiv strikes held out",
               sans(12), INK, W - 2 * margin - 24, 15, 2)
    text_block(draw, (margin + 12, foot_y + 60),
               "CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED single source · CLAIM unverified · "
               "Scenes are drawn, not photos.",
               sans(10), MUTED, W - 2 * margin - 24, 13, 1)

    img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "poster.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
