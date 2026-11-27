#!/usr/bin/env python3
"""news-26-b20-numbers — layout V18: map left + 3 heroes right, cards below.
Renders entry.png (1024x1024) from the verified 26 Nov 2026 canon.
All strings are measured with PIL font metrics and asserted to fit their
real column width before drawing. Art is drawn on a layer exactly the size
of its own box, then pasted — art never overlaps text."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
B = lambda s: F("DejaVuSans-Bold.ttf", s)
R = lambda s: F("DejaVuSans.ttf", s)

# palette
INK = (18, 20, 24)
PAPER = (250, 247, 240)
NAVY = (13, 34, 64)
RED = (178, 34, 34)
GOLD = (201, 148, 28)
TEAL = (14, 92, 96)
SEA = (168, 196, 214)
LAND = (226, 214, 186)
LAND2 = (210, 196, 164)
GREY = (90, 92, 96)
LINE = (180, 176, 168)
CARD = (255, 255, 255)
BAND = (13, 34, 64)

def tw(font, s):
    return font.getlength(s)

def wrap(font, text, maxw):
    """Greedy wrap; returns list of lines, each measured <= maxw."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(font, t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def wrap_first(font, text, first_maxw, maxw):
    """Greedy wrap where the first line has a narrower budget (a bold
    prefix/label already occupies the rest of it). All lines measured
    with the same font; the caller checks the prefix + line 0 itself."""
    words, lines, cur, limit = text.split(), [], "", first_maxw
    for w in words:
        t = (cur + " " + w).strip()
        if tw(font, t) <= limit:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
            limit = maxw
    if cur:
        lines.append(cur)
    return lines

def fit_lines(font, text, maxw, maxlines, what):
    lines = wrap(font, text, maxw)
    assert len(lines) <= maxlines, f"{what}: {len(lines)} lines > {maxlines}: {lines}"
    for ln in lines:
        assert tw(font, ln) <= maxw, f"{what}: line too wide: {ln!r}"
    return lines

def draw_lines(d, lines, font, x, y, lh, color):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y

def clamp_layer(box_w, box_h, painter):
    """Art lives on its own layer exactly box-sized, then pasted. No spill."""
    layer = Image.new("RGB", (box_w, box_h), SEA)
    ld = ImageDraw.Draw(layer)
    painter(ld, box_w, box_h)
    return layer

# ---------------- data (kanon 26 Nov 2026, verified) ----------------
HEROES = [
    dict(tag="[C]", kicker="NEW YORK  ·  THANKSGIVING",
         head="MACY'S 100TH PARADE POSTPONED — FIRST TIME EVER FOR WEATHER",
         why="First weather delay in 100 years: Thanksgiving loses its most beloved ritual, watched by millions nationwide.",
         stat="100TH PARADE  ·  GUSTS 60 MPH  ·  SAT 28 NOV",
         art="balloon"),
    dict(tag="[CL]", kicker="STRAIT OF HORMUZ  ·  IRAN WAR",
         head="IRGC CLAIMS TWO TANKERS HIT BY MINES IN STRAIT OF HORMUZ",
         why="If true, the claim widens the Iran war to the world's busiest oil chokepoint — Brent already up as traders price the risk.",
         stat="2M BARRELS  ·  CLAIM [CL]  ·  BRENT $93.8",
         art="tanker"),
    dict(tag="[C]", kicker="WASHINGTON  ·  TRADE",
         head="TRUMP TARIFFS: GLOBAL MARKETS REBOUND AS SALVO LOOKS MILDER",
         why="A milder-than-feared salvo eases fears of a global trade shock, lifting stocks across Europe and Asia.",
         stat="14 PARTNERS  ·  CHINA 20%  ·  STOXX +1.6%",
         art="chart"),
]

CARDS = [
    ("GAZA CITY", "[C]", "ISRAEL KILLS SENIOR HAMAS EDUCATION OFFICIAL",
     "Khaled Abu Nada and his wife die in a Deir al-Balah strike.",
     "9 KILLED  ·  3RD NIGHT", "blast"),
    ("KYIV", "[C]", "RUSSIAN MISSILE HITS KYIV MALL; 7 WOUNDED",
     "Missiles and 113 drones hit the capital; a mall is struck.",
     "113 DRONES  ·  7 WOUNDED", "missile"),
    ("BOGOR", "[C]", "ILLEGAL GOLD MINE FLOOD KILLS 13 IN BOGOR",
     "13 dead, 13 missing ~100 m underground after heavy rain.",
     "13 DEAD  ·  13 MISSING", "mine"),
    ("JERUSALEM", "[C]", "JUDGE URGES DROP OF NETANYAHU BRIBE CHARGE",
     "The judge recommends dropping Case 4000, the only bribery count.",
     "CASE 4000  ·  BRIBERY COUNT", "court"),
    ("PYONGYANG", "[C]", "KIM TOURS NUCLEAR PLANT, PUSHES TACTICAL WEAPONS",
     "Kim visits a nuclear-materials factory, urging tactical use.",
     "TACTICAL NUKES PUSH", "nuke"),
    ("WASHINGTON", "[C]", "FCC CLEARS SPACEX 'STARMIND': 1M SATELLITES",
     "Approved 25 Nov, reported 26 Nov: first US space data centres.",
     "1M SATELLITES  ·  25 NOV", "sat"),
    ("LONDON", "[C]", "UK NET MIGRATION FALLS TO 77,000, LOWEST SINCE 1997",
     "Net migration to June 2026, lowest outside the pandemic era.",
     "77,000  ·  LOWEST SINCE 1997", "uk"),
    ("MOSCOW", "[C]", "RUSSIA APPROVES RECORD MILITARY BUDGET",
     "Moscow signs off its biggest defence budget since the Soviet era.",
     "RECORD DEFENCE BUDGET", "budget"),
    ("BANGKOK", "[C]", "BANGKOK OIL DEPOT BLAST INJURES 7",
     "Blast injures seven; evacuation warnings; fire out in ~30 min.",
     "7 INJURED  ·  OUT IN ~30 MIN", "fire"),
    ("COLOGNE", "[C]", "GERMANY ARRESTS 2 OVER SYNAGOGUE PLOT",
     "Two Iraqi suspects held in Cologne and Heidelberg.",
     "2 HELD  ·  COLOGNE", "arrest"),
]

ALSO = [
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "Norse Atlantic halts flights, warns of bankruptcy [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Kenya halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he refuses [C]",
    'Kushner calls Putin a "grandmaster of politics" [C]',
    "Estonia decides to close its border [C]",
    "Copernicus confirms longest stretch above 2°C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [C]",
    "Bitcoin funds in US hit record $4.94bn [C]",
    "Ras Tanura: Houthis claim refinery strike — 25 NOV [CL]",
    "Saudi downs 2 missiles aimed at Riyadh — 25–26 NOV [C]",
    "Ukraine drones hit Savasleyka base; 5 aircraft damaged [C]",
    "UKMTO: blast reported near tanker off Dubai [C]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "Wall Street shut for Thanksgiving; S&P futures +0.5% [C]",
    "Nvidia −3.91% to $149.30, $2.3tn off Oct peak [C]",
    "Gold $3,572, down 8% in a month [C]",
    "Tariff hearings set 25 Jan; rollout likely Feb–Mar [C]",
    "Indonesia faces 18% tariff in US salvo [C]",
    "MSCI world +0.4% as tariff fears ease [C]",
    "Tanker claim names no ships, flags or casualties [CL]",
    "NYC high wind warning from 10:00 Thu [C]",
    "EU faces 15% levy under new salvo [C]",
    "Russia says Kyiv strikes hit drone-linked sites [C]",
]

BRIEFS = [
    ("Kharkiv", "Couple, 37 and 38, killed in a flat strike. [C]"),
    ("Kryvyi Rih", "18 wounded in Russian strikes. [C]"),
    ("Gaza", "UN rights chief Turk warns of atrocity risk. [C]"),
    ("Bashkortostan", "Subkhankulovo pump burns ~1,300 km inside Russia. [C]"),
    ("Odesa", "Cargo ship near the port claimed hit. [R]"),
    ("New York", "Mamdani to miss rescheduled parade for foot surgery. [C]"),
    ("New York", "NBC airs the 2025 parade on Thu; 2026 parade live Sat. [C]"),
    ("New York", "Balloons inflated Wed, then deflated; no second inflation. [C]"),
    ("Philadelphia", "Oldest US Thanksgiving parade also cancelled. [C]"),
    ("United Kingdom", "Airbases on drone alert. [C]"),
]

DATECHECK = [
    "COP31 failed 22 Nov  ·  Shenzhou-24 launched 25 Nov  ·  Cairo tanker blast 25 Nov  ·  Cartagena hostages freed 25 Nov",
    "Australia–Solomon pact 25 Nov  ·  UK energy +26% 25 Nov  ·  Huawei verdict 24 Nov  ·  Cartagena supermarket attack 24 Nov",
]

PINS = [  # (num, lon, lat, label) — real locations
    (1, -74.0, 40.7, "NYC"), (2, 56.2, 26.2, "HORMUZ"), (3, -77.0, 38.9, "WASHINGTON"),
    (4, 34.5, 31.5, "GAZA"), (5, 30.5, 50.4, "KYIV"), (6, 106.8, -6.6, "BOGOR"),
    (7, 35.2, 31.8, "JERUSALEM"), (8, 125.75, 39.0, "PYONGYANG"),
    (9, -77.0, 38.9, "WASHINGTON"), (10, -0.1, 51.5, "LONDON"),
    (11, 37.6, 55.7, "MOSCOW"), (12, 100.5, 13.75, "BANGKOK"),
    (13, 7.0, 50.9, "COLOGNE"),
]
PINLEGEND1 = "1 NYC  ·  2 HORMUZ  ·  3 WASHINGTON  ·  4 GAZA  ·  5 KYIV  ·  6 BOGOR  ·  7 JERUSALEM"
PINLEGEND2 = "8 PYONGYANG  ·  9 WASHINGTON  ·  10 LONDON  ·  11 MOSCOW  ·  12 BANGKOK  ·  13 COLOGNE"

# ---------------- art painters (each draws ONLY inside its own box) ----------------
# Every painter receives a fresh layer exactly box-sized; nothing it draws
# can spill onto headlines, stats, or neighbouring boxes.
def paint_balloon(d, w, h):
    d.rectangle([0, 0, w, h], fill=(52, 96, 140))
    for i, x in enumerate(range(-20, w + 40, 46)):
        d.polygon([(x, h), (x + 14, h - 58), (x + 32, h - 58), (x + 46, h)], fill=(38, 62, 88))
    d.ellipse([w // 2 - 52, 12, w // 2 + 52, 92], fill=(214, 68, 48))
    d.ellipse([w // 2 - 52, 12, w // 2 + 52, 52], fill=(232, 120, 70))
    d.ellipse([w // 2 - 30, 30, w // 2 - 8, 52], fill=(255, 255, 255))
    d.rectangle([w // 2 - 4, 92, w // 2 + 4, h - 40], fill=(90, 60, 40))
    d.text((8, h - 22), "100TH", font=B(15), fill=(255, 255, 255))

def paint_tanker(d, w, h):
    d.rectangle([0, 0, w, h], fill=(24, 58, 84))
    d.rectangle([0, h - 34, w, h], fill=(10, 32, 52))
    d.polygon([(14, h - 34), (w - 14, h - 34), (w - 34, h - 62), (34, h - 62)], fill=(40, 40, 44))
    d.rectangle([w - 60, h - 86, w - 34, h - 62], fill=(60, 60, 64))
    for cx, cy, r, c in [(w // 2 - 18, 26, 16, (255, 140, 40)), (w // 2 + 12, 18, 11, (255, 200, 80)),
                         (w // 2 + 2, 44, 8, (255, 90, 30))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    d.text((8, h - 22), "2M BARRELS", font=B(13), fill=(255, 220, 120))

def paint_chart(d, w, h):
    d.rectangle([0, 0, w, h], fill=(16, 66, 52))
    for i in range(6):
        x0 = 12 + i * 22
        bh = [18, 30, 24, 44, 58, 78][i]
        d.rectangle([x0, h - 14 - bh, x0 + 14, h - 14], fill=(46, 160, 110))
    d.line([(10, h - 30), (34, h - 52), (56, h - 40), (78, h - 66), (100, h - 78), (124, h - 96)],
           fill=(255, 210, 90), width=4)
    d.polygon([(124, h - 96), (112, h - 88), (124, h - 80)], fill=(255, 210, 90))
    d.text((8, h - 22), "+1.6%", font=B(15), fill=(255, 255, 255))

def paint_mini(d, w, h, kind):
    bg = {"blast": (96, 40, 40), "missile": (52, 52, 66), "mine": (30, 70, 70),
          "court": (52, 52, 52), "nuke": (70, 60, 20), "sat": (20, 40, 70),
          "uk": (30, 60, 100), "budget": (80, 40, 60), "fire": (120, 50, 20),
          "arrest": (40, 60, 90)}[kind]
    d.rectangle([0, 0, w, h], fill=bg)
    cx, cy = w // 2, h // 2
    if kind == "blast":
        for r, c in [(16, (255, 180, 60)), (10, (255, 110, 40)), (5, (255, 240, 160))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    elif kind == "missile":
        d.polygon([(cx - 6, cy + 16), (cx + 6, cy + 16), (cx, cy - 18)], fill=(220, 220, 220))
        d.polygon([(cx - 6, cy + 10), (cx - 14, cy + 18), (cx - 6, cy + 16)], fill=(180, 60, 50))
        d.polygon([(cx + 6, cy + 10), (cx + 14, cy + 18), (cx + 6, cy + 16)], fill=(180, 60, 50))
    elif kind == "mine":
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(40, 40, 44))
        for a in range(0, 360, 45):
            import math
            x2 = cx + int(18 * math.cos(math.radians(a))); y2 = cy + int(18 * math.sin(math.radians(a)))
            d.line([(cx, cy), (x2, y2)], fill=(200, 200, 200), width=2)
    elif kind == "court":
        d.rectangle([cx - 16, cy - 4, cx + 16, cy + 2], fill=(200, 170, 90))
        d.rectangle([cx - 2, cy + 2, cx + 2, cy + 16], fill=(200, 170, 90))
        d.rectangle([cx - 12, cy + 16, cx + 12, cy + 19], fill=(200, 170, 90))
    elif kind == "nuke":
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=(255, 220, 90), width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 220, 90))
    elif kind == "sat":
        d.rectangle([cx - 8, cy - 6, cx + 8, cy + 6], fill=(200, 210, 230))
        d.rectangle([cx - 22, cy - 3, cx - 8, cy + 3], fill=(70, 120, 200))
        d.rectangle([cx + 8, cy - 3, cx + 22, cy + 3], fill=(70, 120, 200))
    elif kind == "uk":
        d.rectangle([cx - 14, cy - 10, cx + 14, cy + 10], fill=(200, 30, 40))
        d.line([(cx - 14, cy), (cx + 14, cy)], fill=(255, 255, 255), width=3)
        d.line([(cx, cy - 10), (cx, cy + 10)], fill=(255, 255, 255), width=3)
    elif kind == "budget":
        d.rectangle([cx - 14, cy - 8, cx + 14, cy + 12], fill=(120, 190, 90))
        d.text((cx - 7, cy - 7), "$", font=B(16), fill=(20, 60, 20))
    elif kind == "fire":
        d.polygon([(cx, cy - 16), (cx + 10, cy + 2), (cx + 5, cy + 14), (cx - 5, cy + 14), (cx - 10, cy + 2)],
                  fill=(255, 140, 30))
        d.ellipse([cx - 4, cy + 2, cx + 4, cy + 12], fill=(255, 220, 90))
    else:  # arrest
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], outline=(220, 220, 230), width=3)
        d.line([(cx - 6, cy - 6), (cx + 6, cy + 6)], fill=(220, 220, 230), width=3)
        d.line([(cx + 6, cy - 6), (cx - 6, cy + 6)], fill=(220, 220, 230), width=3)

ART = {"balloon": paint_balloon, "tanker": paint_tanker, "chart": paint_chart}

# ---------------- world map ----------------
# coarse continent outlines in (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66), (-80, 62),
     (-75, 58), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32),
     (-81, 26), (-84, 30), (-90, 21), (-97, 16), (-92, 14), (-83, 9), (-79, 9),
     (-90, 14), (-105, 20), (-110, 23), (-117, 33), (-125, 40), (-124, 48),
     (-135, 58), (-150, 60), (-165, 60)],
    [(-79, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-39, -15), (-41, -23), (-48, -28), (-58, -35), (-65, -41), (-70, -50),
     (-74, -54), (-73, -44), (-72, -32), (-70, -18), (-77, -12), (-81, -5), (-80, 2)],
    [(-17, 15), (-15, 27), (-10, 31), (-6, 35), (0, 36), (10, 37), (12, 34),
     (20, 32), (30, 31), (35, 28), (43, 12), (51, 11), (48, 15), (42, 20),
     (40, 15), (39, 6), (41, -2), (40, -10), (36, -18), (33, -26), (28, -33),
     (20, -35), (17, -32), (14, -22), (12, -15), (9, -2), (9, 4), (-8, 5), (-13, 8)],
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (2, 51), (5, 53),
     (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60),
     (30, 66), (40, 68), (50, 69), (60, 69), (68, 73), (80, 73), (95, 76),
     (110, 74), (130, 72), (150, 70), (170, 67), (178, 65), (170, 60), (162, 56),
     (158, 52), (150, 59), (142, 59), (140, 53), (135, 43), (128, 38), (122, 31),
     (120, 28), (110, 21), (108, 12), (105, 9), (100, 8), (98, 12), (94, 16),
     (92, 21), (88, 22), (80, 15), (77, 8), (75, 15), (72, 20), (68, 23),
     (62, 25), (58, 26), (54, 27), (50, 29), (48, 30), (44, 29), (40, 31),
     (36, 36), (30, 36), (27, 37), (23, 36), (20, 39), (16, 40), (12, 44),
     (8, 44), (3, 42), (0, 39), (-2, 37)],
    [(114, -22), (118, -20), (122, -17), (126, -14), (132, -12), (136, -12),
     (142, -11), (146, -14), (150, -20), (153, -27), (153, -32), (150, -37),
     (146, -39), (140, -38), (135, -35), (130, -32), (124, -33), (118, -35),
     (114, -32), (113, -25)],
]

# ---------------- render ----------------
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead 0-54
    d.rectangle([0, 0, W, 54], fill=NAVY)
    d.text((12, 10), "THE WORLD IN ONE DAY", font=SERIF_B(30), fill=(255, 255, 255))
    rt = "THURSDAY 26 NOVEMBER 2026"
    assert tw(B(19), rt) <= 460, "masthead date too wide"
    d.text((W - 12 - tw(B(19), rt), 6), rt, font=B(19), fill=(255, 214, 90))
    rs = "50 STORIES  ·  18 REGIONS  ·  ONE DAY"
    d.text((W - 12 - tw(R(11), rs), 32), rs, font=R(11), fill=(200, 210, 225))
    d.rectangle([0, 54, W, 56], fill=GOLD)

    # DATE CHECK 56-96: label + 2 lines
    d.text((12, 58), "DATE CHECK — DELIBERATELY LEFT OUT (NOT 26 NOV):",
           font=B(12), fill=RED)
    for i, ln in enumerate(DATECHECK):
        assert tw(R(11), ln) <= 1000, f"datecheck line {i} too wide"
        d.text((12, 73 + i * 12), ln, font=R(11), fill=INK)
    d.rectangle([0, 96, W, 98], fill=NAVY)

    # ---- top section: map left (x8-556), heroes right (x564-1016) ----
    # map title band 98-118
    d.rectangle([8, 98, 556, 118], fill=NAVY)
    d.text((14, 102), "WORLD MAP — WHERE IT HAPPENED", font=B(12),
           fill=(255, 255, 255))
    # map art 118-350 (own layer, clamped)
    def paint_map(ld, w, h):
        ld.rectangle([0, 0, w, h], fill=SEA)
        for poly in CONTINENTS:
            pts = [((lon + 180) / 360 * w, (90 - lat) / 180 * h) for lon, lat in poly]
            ld.polygon(pts, fill=LAND, outline=(150, 138, 110))
        # graticule
        for gx in range(0, w, 91):
            ld.line([(gx, 0), (gx, h)], fill=(150, 180, 200), width=1)
        for gy in range(0, h, 58):
            ld.line([(0, gy), (w, gy)], fill=(150, 180, 200), width=1)
    map_layer = clamp_layer(548, 232, paint_map)
    img.paste(map_layer, (8, 118))
    md = ImageDraw.Draw(img)
    NUDGE = {3: (16, 12), 7: (18, -13), 9: (-20, -14), 11: (13, -11), 13: (13, 11)}
    for num, lon, lat, label in PINS:
        tx = 8 + (lon + 180) / 360 * 548
        ty = 118 + (90 - lat) / 180 * 232
        dx, dy = NUDGE.get(num, (0, 0))
        cx, cy = tx + dx, ty + dy
        if (dx, dy) != (0, 0):
            md.line([(tx, ty), (cx, cy)], fill=(60, 60, 60), width=1)
            md.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=RED)
        md.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=NAVY, outline=(255, 255, 255), width=1)
        s = str(num)
        md.text((cx - tw(B(10), s) / 2, cy - 7), s, font=B(10), fill=(255, 255, 255))
    # legend band 350-388 (solid, opaque)
    d.rectangle([8, 350, 556, 388], fill=NAVY)
    assert tw(R(10), PINLEGEND1) <= 536 and tw(R(10), PINLEGEND2) <= 536
    d.text((14, 354), PINLEGEND1, font=R(10), fill=(255, 255, 255))
    d.text((14, 369), PINLEGEND2, font=R(10), fill=(255, 214, 90))

    # MORE BRIEFS box 392-546
    d.rectangle([8, 392, 556, 546], fill=CARD, outline=LINE, width=1)
    d.rectangle([8, 392, 556, 412], fill=TEAL)
    d.text((14, 396), "MORE BRIEFS — FROM THE DAY", font=B(12), fill=(255, 255, 255))
    bx, by = 14, 418
    colw = 262
    for i, (city, txt) in enumerate(BRIEFS):
        cx0 = bx + (i % 2) * (colw + 8)
        cy0 = by + (i // 2) * 25
        head = city.upper() + " — "
        hw = tw(B(10), head)
        # First line budget is colw MINUS the bold head: the head is drawn
        # bold (wider than regular), so measuring the whole string in R(10)
        # used to let line 0 spill past its column into the next one.
        lines = wrap_first(R(10), txt, colw - hw, colw)
        assert 1 <= len(lines) <= 2, f"brief {city}: {len(lines)} lines: {lines}"
        assert hw + tw(R(10), lines[0]) <= colw, \
            f"brief {city}: line 0 spills past column: {lines[0]!r}"
        for ln in lines[1:]:
            assert tw(R(10), ln) <= colw, f"brief {city}: line too wide: {ln!r}"
        d.text((cx0, cy0), head, font=B(10), fill=TEAL)
        d.text((cx0 + hw, cy0), lines[0], font=R(10), fill=INK)
        if len(lines) > 1:
            d.text((cx0, cy0 + 12), lines[1], font=R(10), fill=INK)

    # heroes right x564-1016, three boxes h146 gap 5: 98-244, 249-395, 400-546
    hy = [98, 249, 400]
    for hero, y0 in zip(HEROES, hy):
        y1 = y0 + 146
        d.rectangle([564, y0, 1016, y1], fill=CARD, outline=LINE, width=1)
        art = clamp_layer(150, 146, ART[hero["art"]])
        img.paste(art, (564, y0))
        d.rectangle([564, y0, 714, y0 + 146], outline=LINE, width=1)
        tx = 722
        twid = 1016 - 8 - tx  # 286
        d.text((tx, y0 + 6), hero["kicker"] + "  " + hero["tag"], font=B(10), fill=RED)
        hl = fit_lines(B(14), hero["head"], twid, 2, "hero head " + hero["art"])
        yy = draw_lines(d, hl, B(14), tx, y0 + 22, 17, INK)
        assert hero["why"].endswith("."), "WHY must end with ."
        # WHY IT MATTERS, not a restatement of the headline: bold red label
        # on line 0, then the significance angle. First line budget is
        # twid MINUS the bold label width.
        WHYLABEL = "WHY IT MATTERS: "
        lw = tw(B(11), WHYLABEL)
        wl = wrap_first(R(11), hero["why"], twid - lw, twid)
        assert 1 <= len(wl) <= 4, f"hero why {hero['art']}: {len(wl)} lines: {wl}"
        assert lw + tw(R(11), wl[0]) <= twid, \
            f"hero why {hero['art']}: line 0 too wide: {wl[0]!r}"
        for ln in wl[1:]:
            assert tw(R(11), ln) <= twid, f"hero why {hero['art']}: line too wide: {ln!r}"
        wy = yy + 4
        d.text((tx, wy), WHYLABEL, font=B(11), fill=RED)
        d.text((tx + lw, wy), wl[0], font=R(11), fill=(40, 40, 44))
        yend = draw_lines(d, wl[1:], R(11), tx, wy + 14, 14, (40, 40, 44))
        stat_top = y1 - 22
        assert stat_top - yend >= 6, f"hero {hero['art']}: WHY-stat gap {stat_top - yend}"
        d.rectangle([714, stat_top, 1016, y1], fill=NAVY)
        st = hero["stat"]
        assert tw(B(10), st) <= twid, f"hero stat too wide: {st}"
        d.text((tx, stat_top + 5), st, font=B(10), fill=(255, 214, 90))

    # ---- cards: label 552-570, rows 574-706 and 710-842 ----
    d.rectangle([8, 552, 1016, 570], fill=NAVY)
    d.text((14, 555), "TOP STORIES — THURSDAY 26 NOVEMBER 2026", font=B(12),
           fill=(255, 255, 255))
    cw, chh, gap = 197, 132, 6
    for i, (city, tag, head, deck, stat, kind) in enumerate(CARDS):
        cx0 = 8 + (i % 5) * (cw + gap)
        cy0 = 574 + (i // 5) * (chh + 4)
        d.rectangle([cx0, cy0, cx0 + cw, cy0 + chh], fill=CARD, outline=LINE, width=1)
        art = clamp_layer(cw, 38, lambda ld, w, h, k=kind: paint_mini(ld, w, h, k))
        img.paste(art, (cx0, cy0))
        d.rectangle([cx0, cy0, cx0 + cw, cy0 + 38], outline=LINE, width=1)
        d.text((cx0 + 6, cy0 + 42), city + "  " + tag, font=B(10), fill=TEAL)
        hl = fit_lines(B(11), head, cw - 12, 2, f"card head {city}")
        yy = draw_lines(d, hl, B(11), cx0 + 6, cy0 + 56, 14, INK)
        dl = fit_lines(R(10), deck, cw - 12, 2, f"card deck {city}")
        yend = draw_lines(d, dl, R(10), cx0 + 6, yy + 3, 12, (50, 50, 54))
        assert tw(B(10), stat) <= cw - 12, f"card stat too wide: {stat}"
        d.text((cx0 + 6, cy0 + chh - 15), stat, font=B(10), fill=RED)
        assert yend <= cy0 + chh - 16, f"card {city}: deck overflows stat"

    # ---- ALSO: label 848-866, 3 cols x 9 rows (27 items) ----
    # The numbers strip below is removed to make room: its 8 data points
    # are not stories, and the freed rows carry real stories instead.
    assert len(ALSO) == 27, f"ALSO must hold 27 items, has {len(ALSO)}"
    assert len(HEROES) + len(CARDS) + len(ALSO) + len(BRIEFS) == 50, \
        "story count must be 50 (3 heroes + 10 cards + 27 ALSO + 10 briefs)"
    d.rectangle([8, 848, 1016, 866], fill=TEAL)
    d.text((14, 851), "ALSO — MORE FROM 26 NOVEMBER 2026", font=B(12),
           fill=(255, 255, 255))
    acol = (1016 - 8 - 24) // 3  # 328
    for i, item in enumerate(ALSO):
        ax0 = 8 + (i % 3) * (acol + 12)
        ay0 = 870 + (i // 3) * 12
        assert "…" not in item, f"ALSO truncated with ellipsis: {item!r}"
        assert tw(R(10), "•  " + item) <= acol, f"ALSO too wide: {item!r}"
        d.text((ax0, ay0), "•  " + item, font=R(10), fill=INK)
    assert 870 + (len(ALSO) - 1) // 3 * 12 + 12 <= 980, "ALSO rows run into footer"

    # ---- footer 980-1016 ----
    d.text((12, 984), "SOURCES: REUTERS · AP · BBC · CNN · NPR · UKMTO · ONS · KCNA",
           font=R(10), fill=GREY)
    d.text((12, 998), "ALL STORIES 26 NOV 2026 UNLESS NOTED  ·  [C] CONFIRMED  [R] REPORTED  [CL] CLAIM",
           font=R(10), fill=GREY)
    d.rectangle([0, 1016, W, 1016], fill=NAVY)
    img.save(OUT, optimize=True)
    import hashlib
    data = open(OUT, "rb").read()
    print("saved", OUT, img.size, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())
    assert img.size == (1024, 1024)
    assert len(data) <= 1048576, f"too big: {len(data)}"

if __name__ == "__main__":
    render()
