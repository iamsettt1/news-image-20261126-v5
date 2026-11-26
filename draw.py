# draw.py - builds entry.png for news-image-20261126 (v16).
# Broadsheet layout: big serif type, one readable line of context per story.
# All 36 stories broke or developed on Thursday 26 November 2026.
from PIL import Image, ImageDraw, ImageFont

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIFI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"

W = H = 1024
BG = (247, 242, 231)
INK = (26, 24, 20)
RED = (178, 34, 28)
BLUE = (30, 70, 140)
GREY = (110, 104, 92)
DETAIL = (62, 58, 50)
BOXLINE = (120, 112, 96)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def F(path, size):
    return ImageFont.truetype(path, size)

def tw(s, font):
    return d.textlength(s, font=font)

def text(x, y, s, font, color=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=color, anchor=anchor)

def fit(s, path, size, maxw, minsize=9):
    while size > minsize and tw(s, F(path, size)) > maxw:
        size -= 1
    return F(path, size)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def rule(y, x0=16, x1=1008, color=INK, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)

def chip(x_right, y, label, color):
    fnt = F(SERIFB, 10)
    w = tw(label, fnt) + 12
    d.rectangle([x_right - w, y, x_right, y + 15], outline=color, width=1)
    text(x_right - w + 6, y + 2, label, fnt, color)
    return w

REGIONS = {"AM": (178, 34, 28), "AS": (30, 110, 60), "EU": (30, 70, 140),
           "AF": (198, 128, 30), "ME": (122, 62, 152), "OC": (18, 128, 138)}

# ---------- Masthead ----------
rule(14, width=3)
text(512, 22, "THE WORLD ON THURSDAY", fit("THE WORLD ON THURSDAY", SERIFB, 54, 980), INK, anchor="ma")
rule(84, width=3)
text(512, 90, "THURSDAY 26 NOVEMBER 2026", F(SERIFB, 17), INK, anchor="ma")
sf = "Tariff shock rolls into Asia, India keeps two anniversaries on one date, and a storm threatens New York's 100th Thanksgiving parade."
for i, ln in enumerate(wrap(sf, F(SERIFI, 15), 940)):
    text(512, 112 + i * 19, ln, F(SERIFI, 15), DETAIL, anchor="ma")

# ---------- Stat strip ----------
SY = 156
boxes = [("36", "STORIES"), ("6", "REGIONS"), ("5", "AGENCIES")]
for i, (num, lab) in enumerate(boxes):
    bx = 16 + i * 333
    d.rectangle([bx, SY, bx + 325, SY + 34], outline=BOXLINE, width=1)
    text(bx + 14, SY + 5, num, F(SERIFB, 24), RED)
    text(bx + 14 + tw(num, F(SERIFB, 24)) + 8, SY + 11, lab, F(SERIFB, 15), INK)
seg = [("AM", 9), ("AS", 10), ("EU", 9), ("AF", 4), ("ME", 3), ("OC", 1)]
sx = 16
for reg, n in seg:
    wseg = 992 * n / 36
    d.rectangle([sx, SY + 42, sx + wseg, SY + 52], fill=REGIONS[reg])
    sx += wseg
tally = "AMERICAS 9  -  ASIA 10  -  EUROPE 9  -  AFRICA 4  -  MIDDLE EAST 3  -  OCEANIA 1"
text(512, SY + 56, tally, F(SERIF, 12), GREY, anchor="ma")

# ---------- Lead scenes ----------
LY = 232
LW = 325
LX = [16, 349, 682]
SH = 108

def badge(x, y, n):
    d.ellipse([x, y, x + 26, y + 26], fill=RED)
    text(x + 13, y + 4, str(n), F(SERIFB, 15), (255, 252, 244), anchor="ma")

def scene_parade(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(38, 48, 74), outline=INK, width=2)
    for bx, bw, bh in [(4, 34, 52), (44, 26, 72), (76, 30, 44), (238, 28, 62), (272, 24, 46), (300, 21, 56)]:
        d.rectangle([x + bx, y1 - bh, x + bx + bw, y1], fill=(16, 20, 34))
        for wy in range(y1 - bh + 6, y1 - 6, 12):
            for wx in range(x + bx + 4, x + bx + bw - 3, 9):
                d.rectangle([wx, wy, wx + 3, wy + 5], fill=(250, 220, 130))
    d.ellipse([x + 128, y0 + 12, x + 208, y0 + 66], fill=(238, 234, 220), outline=INK, width=2)
    d.ellipse([x + 158, y0 + 30, x + 168, y0 + 40], fill=INK)
    d.ellipse([x + 172, y0 + 30, x + 182, y0 + 40], fill=INK)
    d.polygon([(x + 164, y0 + 46), (x + 176, y0 + 46), (x + 170, y0 + 54)], fill=RED)
    for ly_ in (20, 34, 48):
        d.line([(x + 216, y0 + ly_), (x + 268, y0 + ly_ - 6)], fill=(170, 190, 220), width=3)
    d.rectangle([x, y1 - 20, x + 128, y1], fill=RED)
    text(x + 8, y1 - 16, "WINDS RISING", F(SERIFB, 12), (255, 252, 244))

def scene_india(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(250, 240, 220), outline=INK, width=2)
    d.rectangle([x, y0, x + LW, y0 + 30], fill=(232, 140, 50))
    d.rectangle([x, y0 + 60, x + LW, y1], fill=(40, 110, 62))
    d.ellipse([x + 146, y0 + 34, x + 178, y0 + 58], outline=BLUE, width=3)
    for r in range(2):
        for i in range(9):
            cx = x + 16 + i * 34 + (r % 2) * 10
            cy = y0 + 74 + r * 16
            d.rectangle([cx + 3, cy, cx + 6, cy + 11], fill=(250, 246, 230))
            d.polygon([(cx + 4.5, cy - 5), (cx + 2, cy + 1), (cx + 7, cy + 1)], fill=(250, 180, 60))

def scene_chess(x):
    y0, y1 = LY, LY + SH
    d.rectangle([x, y0, x + LW, y1], fill=(34, 52, 40), outline=INK, width=2)
    sq = 13
    for r in range(6):
        for c in range(6):
            if (r + c) % 2 == 0:
                d.rectangle([x + 14 + c * sq, y0 + 14 + r * sq, x + 14 + (c + 1) * sq, y0 + 14 + (r + 1) * sq], fill=(232, 226, 204))
    d.rectangle([x + 120, y0 + 22, x + 196, y0 + 66], fill=(240, 238, 230), outline=INK, width=2)
    text(x + 158, y0 + 32, "1:32", F(SERIFB, 24), INK, anchor="ma")
    d.rectangle([x + 212, y0 + 22, x + 288, y0 + 66], fill=(240, 238, 230), outline=INK, width=2)
    text(x + 250, y0 + 32, "1:32", F(SERIFB, 24), RED, anchor="ma")
    d.rectangle([x + 212, y0 + 74, x + 288, y0 + 94], fill=RED)
    text(x + 250, y0 + 79, "GAME 3", F(SERIFB, 12), (255, 252, 244), anchor="ma")
    text(x + 120, y0 + 78, "GENEVA", F(SERIFB, 12), (240, 238, 230))

def lead(i, headline, context, source, badge_label, scene):
    x = LX[i]
    scene(x)
    badge(x + 8, LY + 8, i + 1)
    yy = LY + SH + 8
    for ln in wrap(headline, F(SERIFB, 20), LW - 4):
        text(x, yy, ln, F(SERIFB, 20), INK)
        yy += 24
    for ln in wrap(context, F(SERIF, 14), LW - 4):
        text(x, yy + 2, ln, F(SERIF, 14), DETAIL)
        yy += 18
    text(x, 452, "SOURCE: " + source, F(SERIF, 11), GREY)
    chip(x + LW, 450, badge_label, RED if badge_label == "CLAIM" else BLUE)

lead(0, "Storm winds threaten Macy's 100th parade",
     "A nor'easter brings gusts to New York as the parade steps off; a high-wind warning follows in the afternoon.",
     "REUTERS", "OFFICIAL", scene_parade)
lead(1, "India marks Constitution Day in New Delhi",
     "President Murmu leads Samvidhan Divas for the 1949 adoption; Mumbai marks 18 years since 26/11.",
     "ANI", "OFFICIAL", scene_india)
lead(2, "Gukesh meets Sindarov in Game 3 in Geneva",
     "The world title match is level after two draws; Game 3 is played today with Sindarov holding the white pieces.",
     "REUTERS", "OFFICIAL", scene_chess)
rule(464, width=1)

# ---------- Tiles (stories 4-13) ----------
TY = 472
TW_ = 193
TH = 106

def tile_scene(kind, x, y, w):
    h = 46
    if kind == "chart":
        d.rectangle([x, y, x + w, y + h], fill=(243, 226, 206), outline=INK, width=1)
        pts = [(x + 6, y + 12), (x + 50, y + 8), (x + 94, y + 18), (x + 138, y + 14), (x + 168, y + 30), (x + w - 8, y + 38)]
        d.line(pts, fill=RED, width=4, joint="curve")
    elif kind == "candles":
        d.rectangle([x, y, x + w, y + h], fill=(52, 58, 48), outline=INK, width=1)
        for r in range(2):
            for i in range(7):
                cx = x + 12 + i * 25 + (r % 2) * 8
                cy = y + 8 + r * 18
                d.rectangle([cx + 3, cy, cx + 6, cy + 12], fill=(238, 234, 220))
                d.polygon([(cx + 4.5, cy - 4), (cx + 2, cy + 2), (cx + 7, cy + 2)], fill=(250, 180, 60))
    elif kind == "orbit":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 52), outline=INK, width=1)
        d.ellipse([x + w - 62, y + 6, x + w - 14, y + 40], fill=(168, 164, 158), outline=(90, 88, 84), width=1)
        d.arc([x + 20, y - 6, x + w - 30, y + h + 8], start=200, end=330, fill=(250, 205, 60), width=3)
        d.rectangle([x + 18, y + 18, x + 38, y + 26], fill=(200, 204, 214))
    elif kind == "bolt":
        d.rectangle([x, y, x + w, y + h], fill=(44, 52, 68), outline=INK, width=1)
        d.polygon([(x + w // 2 + 8, y + 4), (x + w // 2 - 8, y + 26), (x + w // 2 + 1, y + 26), (x + w // 2 - 4, y + 42), (x + w // 2 + 16, y + 20), (x + w // 2 + 6, y + 20)], fill=(250, 205, 60))
    elif kind == "env":
        d.rectangle([x, y, x + w, y + h], fill=(240, 236, 224), outline=INK, width=1)
        d.rectangle([x + 30, y + 8, x + w - 30, y + 38], outline=INK, width=2)
        d.line([(x + 30, y + 8), (x + w // 2, y + 24), (x + w - 30, y + 8)], fill=INK, width=2)
        d.ellipse([x + w - 52, y + 26, x + w - 40, y + 38], fill=RED)
    elif kind == "drop":
        d.rectangle([x, y, x + w, y + h], fill=(190, 214, 232), outline=INK, width=1)
        d.polygon([(x + 40, y + 38), (x + 58, y + 6), (x + 76, y + 38)], outline=INK, width=3)
        d.polygon([(x + w - 60, y + 12), (x + w - 52, y + 26), (x + w - 54, y + 32), (x + w - 42, y + 32), (x + w - 40, y + 26)], fill=(250, 205, 60))
    elif kind == "bank":
        d.rectangle([x, y, x + w, y + h], fill=(190, 214, 232), outline=INK, width=1)
        d.polygon([(x + w // 2, y + 4), (x + 30, y + 16), (x + w - 30, y + 16)], fill=(240, 238, 230), outline=INK, width=1)
        for i in range(4):
            d.rectangle([x + 40 + i * 26, y + 20, x + 48 + i * 26, y + 36], fill=(240, 238, 230), outline=INK, width=1)
    elif kind == "burst":
        d.rectangle([x, y, x + w, y + h], fill=(70, 60, 52), outline=INK, width=1)
        import math
        cx, cy = x + w // 2, y + h // 2
        pts = []
        for k in range(16):
            ang = k * math.pi / 8
            r = 17 if k % 2 == 0 else 8
            pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
        d.polygon(pts, fill=(250, 160, 60))
    elif kind == "pct":
        d.rectangle([x, y, x + w, y + h], fill=(243, 226, 206), outline=INK, width=1)
        d.ellipse([x + 40, y + 6, x + 62, y + 28], outline=RED, width=4)
        d.ellipse([x + w - 62, y + 18, x + w - 40, y + 40], outline=RED, width=4)
        d.line([(x + w - 56, y + 8), (x + 48, y + 38)], fill=RED, width=5)
    elif kind == "sat":
        d.rectangle([x, y, x + w, y + h], fill=(24, 28, 52), outline=INK, width=1)
        d.ellipse([x + w - 70, y + 16, x + w - 6, y + 44], fill=(90, 140, 90), outline=(60, 100, 60), width=1)
        d.rectangle([x + 30, y + 16, x + 52, y + 26], fill=(200, 204, 214))
        d.rectangle([x + 12, y + 12, x + 28, y + 30], fill=(90, 120, 190))
        d.rectangle([x + 54, y + 12, x + 70, y + 30], fill=(90, 120, 190))

TILES = [
    (4, "chart", "Tariff shock rolls into Asia", "REUTERS", "OFFICIAL"),
    (5, "candles", "Russia's war toll nears 500,000", "BBC", "CLAIM"),
    (6, "sat", "Pakistani astronaut joins Tiangong", "REUTERS", "OFFICIAL"),
    (7, "orbit", "BepiColombo makes its close Mercury pass", "ESA/JPL", "OFFICIAL"),
    (8, "pct", "China hit with an extra 20% US tariff", "REUTERS", "OFFICIAL"),
    (9, "bolt", "Fresh strikes hit Ukraine energy sites", "REUTERS", "WIRE"),
    (10, "env", "Britain writes to 100,000 reservists", "BBC", "OFFICIAL"),
    (11, "drop", "Petrobras sets out a $122bn plan", "REUTERS", "OFFICIAL"),
    (12, "bank", "Venezuela's debt stock put at $237.5bn", "REUTERS", "DATA"),
    (13, "burst", "Israeli strike kills Hamas chief in Gaza", "REUTERS", "WIRE"),
]
for i, (num, kind, head, src, bd) in enumerate(TILES):
    tx = 16 + (i % 5) * 200
    ty = TY + (i // 5) * (TH + 8)
    tile_scene(kind, tx, ty, TW_)
    badge(tx + 5, ty + 5, num)
    yy = ty + 52
    for ln in wrap(head, F(SERIFB, 13), TW_ - 2):
        text(tx, yy, ln, F(SERIFB, 13), INK)
        yy += 16
    text(tx, ty + TH - 14, src, F(SERIF, 10), GREY)
    chip(tx + TW_, ty + TH - 16, bd, RED if bd == "CLAIM" else BLUE)
rule(TY + 2 * TH + 12, width=1)

# ---------- The day in UTC ----------
text(16, 704, "THE DAY IN UTC", F(SERIFB, 13), RED)
TL = [
    ("ALL DAY", "US markets shut for Thanksgiving"),
    ("ALL DAY", "India marks Constitution Day"),
    ("13:30 UTC", "Macy's parade steps off, New York"),
    ("14:00 UTC", "Chess Game 3 begins in Geneva"),
    ("15:00 UTC", "New York high-wind warning begins"),
    ("15:48 UTC", "BepiColombo passes over Mercury"),
]
for i, (tm, ev) in enumerate(TL):
    tx = 16 + (i % 3) * 333
    ty = 724 + (i // 3) * 20
    text(tx, ty, tm, F(SERIFB, 12), RED)
    text(tx + tw(tm, F(SERIFB, 12)) + 7, ty, ev, fit(ev, SERIF, 12, 325 - tw(tm, F(SERIFB, 12)) - 8), INK)
rule(772, width=1)

# ---------- Map + also list ----------
text(16, 780, "WHERE IT HAPPENED - PINS 1-13", F(SERIFB, 12), INK)
text(506, 780, "AND ALSO - STORIES 14-36", F(SERIFB, 12), INK)
CONTINENTS = [
    [(-165, 68), (-140, 70), (-125, 49), (-122, 37), (-110, 30), (-97, 26), (-90, 21), (-86, 13), (-83, 9), (-90, 14), (-97, 16), (-105, 20), (-114, 29), (-125, 40), (-132, 52), (-152, 60), (-165, 68), (-140, 72), (-110, 73), (-95, 80), (-85, 70), (-80, 62), (-76, 58), (-65, 50), (-70, 44), (-74, 40), (-76, 35), (-81, 31), (-84, 30), (-89, 30), (-94, 29), (-97, 26)],
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18), (-70, -23), (-70, -30), (-71, -38), (-73, -44), (-74, -50), (-68, -54), (-66, -50), (-68, -40), (-62, -35), (-58, -30), (-48, -24), (-41, -18), (-35, -8), (-35, -6), (-44, -2), (-50, 0), (-54, 3), (-61, 7), (-68, 10), (-72, 12), (-77, 8)],
    [(-9, 43), (-2, 44), (0, 46), (-4, 48), (-1, 50), (2, 51), (5, 53), (8, 55), (8, 57), (12, 56), (18, 56), (21, 55), (24, 58), (30, 60), (28, 66), (20, 70), (12, 66), (5, 60), (5, 58), (3, 53), (7, 50), (10, 48), (14, 45), (19, 42), (23, 40), (28, 41), (30, 46), (28, 48), (23, 48), (19, 46), (12, 44), (3, 43), (-9, 37), (-9, 43)],
    [(-17, 15), (-10, 5), (-5, 5), (3, 6), (8, 4), (9, -1), (13, -8), (12, -15), (14, -22), (17, -29), (19, -34), (27, -34), (31, -29), (32, -24), (35, -20), (36, -15), (40, -10), (41, -2), (48, 2), (51, 10), (44, 11), (43, 12), (38, 18), (36, 22), (33, 27), (32, 31), (30, 31), (22, 33), (15, 32), (10, 34), (10, 31), (0, 36), (-6, 35), (-10, 31), (-16, 24), (-17, 20), (-17, 15)],
    [(30, 46), (40, 45), (50, 42), (60, 40), (70, 38), (80, 35), (90, 33), (100, 30), (110, 28), (122, 30), (122, 22), (115, 20), (108, 15), (106, 8), (103, 2), (100, 6), (98, 12), (92, 15), (90, 20), (86, 20), (80, 15), (77, 8), (80, 13), (85, 19), (88, 22), (92, 21), (97, 26), (100, 29), (105, 32), (110, 35), (118, 38), (122, 38), (127, 40), (130, 42), (135, 45), (142, 50), (150, 55), (160, 60), (170, 66), (178, 65), (170, 60), (160, 55), (150, 50), (140, 45), (130, 40), (120, 35), (110, 32), (100, 32), (90, 30), (80, 28), (70, 25), (60, 25), (50, 28), (45, 30), (40, 35), (35, 40), (30, 46), (48, 42), (55, 45), (65, 48), (75, 50), (85, 50), (95, 52), (105, 55), (115, 58), (125, 62), (135, 66), (145, 70), (155, 72), (140, 74), (120, 73), (100, 72), (80, 70), (60, 68), (45, 66), (35, 60), (30, 52)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32), (134, -33), (137, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -27), (151, -24), (146, -19), (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (117, -20), (113, -22)],
]
def in_land(lon, lat):
    for poly_ in CONTINENTS:
        inside = False
        n = len(poly_)
        for i in range(n):
            x1, y1 = poly_[i]
            x2, y2 = poly_[(i + 1) % n]
            if (y1 > lat) != (y2 > lat):
                xin = x1 + (lat - y1) * (x2 - x1) / (y2 - y1)
                if lon < xin:
                    inside = not inside
        if inside:
            return True
    return False

MAPX, MAPY, MAPW, MAPH = 16, 800, 470, 140
for gx in range(104):
    lon = -170 + gx * 3.4
    for gy in range(20):
        lat = 74 - gy * 7.2
        if in_land(lon, lat):
            cx = MAPX + (lon + 180) / 360 * MAPW
            cy = MAPY + (74 - lat) / 140 * MAPH
            d.ellipse([cx - 1.6, cy - 1.6, cx + 1.6, cy + 1.6], fill=(150, 142, 120))
PINS = [(-74, 40, "1"), (77, 28, "2"), (6, 46, "3"), (121, 31, "4"), (32, 49, "5"),
        (100, 35, "6"), (8, 49, "7"), (116, 40, "8"), (30, 50, "9"), (0, 51, "10"),
        (-52, -10, "11"), (-67, 10, "12"), (34, 31, "13")]
for lon, lat, lab in PINS:
    cx = MAPX + (lon + 180) / 360 * MAPW
    cy = MAPY + (74 - lat) / 140 * MAPH
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED)
    text(cx, cy - 5, lab, F(SERIFB, 9), (255, 252, 244), anchor="ma")

ALSO = [
    "Sudan drone strikes kill 19 - Reuters",
    "Cairo tanker fire kills 30 - Reuters",
    "Colombia frees 20 hostages - AP",
    "Mississippi plane crash kills six - AP",
    "Lebanon opens a second airport - Reuters",
    "Ramaphosa wins his court case - BBC",
    "N. Korea expels Swiss envoy - AP",
    "Malaysia sues Google for $146m - Reuters",
    "Gold mine flood kills nine - Reuters",
    "US consumer mood brightens - Reuters",
    "Fed officials split on inflation - Reuters",
    "Canada holds its inflation line - AP",
    "Ireland neutrality fight grows - BBC",
    "UK nurses seek legal protection - BBC",
    "Solomon-Australia security pact - AP",
    "Vietnam farms go green - Reuters",
    "South Korea boosts electric cars - AP",
    "Suez Canal income recovers - AP",
    "Hardship deepens across Iran - Reuters",
    "France pushes key minerals - Reuters",
    "Poland sounds airspace alert - AP",
    "Mumbai marks 18 years since 26/11 - ANI",
    "Asteroid crater images released - AP",
]
for i, s in enumerate(ALSO):
    col = 0 if i < 12 else 1
    row = i if i < 12 else i - 12
    ax = 506 + col * 256
    ay = 800 + row * 12.3
    text(ax, ay, f"{i + 14}.", F(SERIFB, 12), RED)
    text(ax + 26, ay, s, fit(s, SERIF, 12, 226), INK)

# ---------- Date check ----------
DY = 948
d.rectangle([16, DY, 1008, DY + 44], outline=RED, width=2)
text(28, DY + 5, "DATE CHECK - NOT 26 NOVEMBER:", F(SERIFB, 12), RED)
DC = ["Turkey pardons ceremony - 24 Nov", "Tariffs announced in Washington - 25 Nov",
      "Nvidia sell-off - 25 Nov", "Shenzhou-24 launch - 25 Nov",
      "COP31 summit, Antalya - 9-20 Nov", "DART asteroid impact - 2022"]
for i, s in enumerate(DC):
    dx = 28 + (i % 3) * 330
    dy = DY + 21 + (i // 3) * 12
    text(dx, dy, s, fit(s, SERIF, 10, 322), DETAIL)

# ---------- Footer ----------
ft = "Every story here broke or developed on Thursday 26 November 2026. Scenes are drawings, not photographs."
text(512, 998, ft, F(SERIFI, 11), DETAIL, anchor="ma")
lg = "HOW SURE: OFFICIAL = announced by the authority - DATA = figures released today - CLAIM = one side's own count - WIRE = agency report of an event"
text(512, 1012, lg, fit(lg, SERIF, 8, 992), GREY, anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261126/repo-v5/entry.png")
print("saved entry.png")
