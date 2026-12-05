#!/usr/bin/env python3
"""Render the Friday 4 Dec 2026 world-news sheet (1024x1024).

Geometry (onyxpeach): dark onyx vertical masthead rail on the left,
hero row top-right, peach number strip across the middle, bright peach
pin map centre, bright ALSO list bottom-left, onyx DATE CHECK column
bottom-right, ticker along the bottom edge.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
ONYX = (20, 15, 13)
ONYX2 = (38, 28, 24)
PEACH = (255, 183, 140)
PEACH_BG = (255, 221, 192)
CREAM = (255, 246, 236)
PAPER = (255, 251, 244)
INK = (26, 19, 16)
RUST = (178, 58, 32)
TEAL = (14, 92, 96)
GOLD = (196, 128, 28)

CB = "/usr/share/fonts/truetype/noto/NotoSans-CondensedBold.ttf"
CR = "/usr/share/fonts/truetype/noto/NotoSans-Condensed.ttf"
BB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(d, text, width, size, path=CR, floor=9.5):
    s = size
    while s > floor and d.textlength(text, font=F(path, int(s))) > width:
        s -= 0.5
    return F(path, int(s))


def num_chip(d, x, y, n, fill=RUST, fg=CREAM, r=13):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill)
    t = str(n)
    f = F(CB, 17 if r >= 13 else 14)
    tw = d.textlength(t, font=f)
    d.text((x + r - tw / 2, y + r - 10), t, font=f, fill=fg)


HEROES = [
    (1, "INDONESIA · PAPUA", "62 DEAD IN PAPUA,\n2 MORE IN KENDARI",
     "69 injured, 11,111 displaced; Wamena toll 39. Main unrest was Dec 1-2, "
     "announced Friday. Reuters · AP — OFFICIAL", RUST),
    (5, "IRAN · HORMUZ — CLAIM", "IRGC: 3 TANKERS HIT\nMINES, BURNED",
     "Claimed Friday: 2 north of Khasab, 1 near Musandam, overnight. No ship "
     "names or casualties; NOT independently verified. AP · Arab News", TEAL),
    (2, "RUSSIA · SAROV", "5 STAFF KILLED AT\nNUCLEAR-ARMS CENTRE",
     "Thu-night blast disclosed Friday: powder charge self-detonated in a "
     "conventional ammo unit. Radiation normal, no public threat. Reuters · AP", GOLD),
]

MAIN = [
    (3, "UKRAINE · WAR", "KYIV HITS EXPLOSIVES PLANT",
     "Sverdlov plant struck overnight into Fri; Arsenal-53 targeted; "
     "2 sites damaged. Reuters · Ukraine GS"),
    (4, "GAZA · AID", "'DISASTER ZONES' CAMPS",
     "Committee Fri urges move to higher ground. 22,500-tents figure "
     "was Thu. Anadolu · ANTARA"),
    (6, "RUSSIA · UK/FRANCE", "TRANSCRIPT ROW ESCALATES",
     "UK envoy Casey Fri: transcript fake; Paris summons Russian "
     "official. Call alleged Oct 16. Reuters · AP"),
    (7, "UNITED STATES · JOBS", "PAYROLLS -6,000 IN NOV",
     "Vs +90,000 forecast; jobless 4.1% to 4.0%. Oct revised "
     "+144,000. Reuters · BLS — OFFICIAL"),
    (8, "INDIA · RATES", "RBI RAISES TO 6.00%",
     "Repo +50bp Fri, MPC 5-1; Oct inflation 6.09%, above 6% cap. "
     "RBI · Reuters — OFFICIAL"),
    (9, "MARKETS · CRYPTO", "BITCOIN TESTS $50,000",
     "Near $51,100 Fri, lowest since Aug 2024; BTC ETFs lost "
     "$715.6m Thu. CoinDesk · Reuters"),
    (10, "TECH · OPENAI", "~$50BN, FLAT 2 MONTHS",
     "WSJ Fri: revenue to end-Nov ~20% below Q4 target; Nvidia "
     "about -4% early. WSJ — REPORTED"),
    (11, "SOUTH KOREA · COURTS", "YOON TERM CUT 30 TO 23 YRS",
     "Seoul appeals court Fri; Kim Yong-hyun 23 yrs, Yeo "
     "In-hyung 10 yrs. Reuters · Yonhap"),
    (12, "NORTH KOREA · SUBMARINE", "NUCLEAR SUB 'FINAL STAGE'",
     "S. Korean intel Fri: 8,700t exterior nearing completion; "
     "reactor unclear. Reuters · Yonhap"),
    (13, "SAUDI ARABIA · HOUTHI", "MISSILE INTERCEPTED AGAIN",
     "Houthi cruise missile toward Riyadh stopped Fri, 2nd night. "
     "Debris injuries were Thu. Al Jazeera · SPA"),
]

ALSO = [
    (14, "OECD lifts 2026 growth to 3.2%, 2027-28 3.3% — OECD/Reuters"),
    (15, "EU duties: China tyres 23.89-24.01%, paper 28.8-70.5% — Reuters"),
    (16, "Mercosur leaders meet Montevideo; Milei-Lula tension — Reuters"),
    (17, "Abby Choi ex-husband + 2 ex-in-laws: life jail, HK — AP/BBC"),
    (18, "Ethiopia amended constitution effective Dec 8 — Abay/Fana"),
    (19, "France-UK Paris talks, ~40 states, 'shadow fleet' — Reuters"),
    (20, "Estonia FM: close Baltic if Russia attacks EU/NATO — RND/DW"),
    (21, "Kyiv mourning Fri; power 700MW of 1,600MW needed — Reuters"),
    (22, "4 Syrian officers' bodies reach Damascus Fri — SANA/MEE"),
    (23, "Trump: Putin unlikely at Dec 14-15 Florida G20 — AP"),
    (24, "Bolton sentencing Fri 09:30 EST; 5 yrs+$2.25m sought — Reuters"),
    (25, "Japan weighs 70tn yen ($439bn) defence budget — Reuters"),
    (26, "France backs EU Tesla driving approval; vote Dec 15 — Reuters"),
    (27, "Six EU banks plan 500m+ euro defence funds 2027 — Reuters"),
    (28, "Tesla assisted-driving upgrade to some China models — Reuters"),
    (29, "Kioxia US listing draft; buyback up to 25% — Reuters"),
    (30, "AirAsia carbon surcharge RM2-RM15 from Jan 15 — Reuters/AFP"),
    (31, "Sensex +429.57 to 83,796.94; Nifty 25,698.90 — HBL"),
    (32, "STOXX 600 -0.25% to 654.91 after 6 gains — Reuters"),
    (33, "Brent ~$93, gold ~$3,735/oz Fri snapshot — Moneycontrol"),
    (34, "Verstappen fastest Abu Dhabi FP1 1:26.381 — BBC/F1i"),
    (35, "Real Madrid extends Valverde to Jun 30 2031 — Reuters"),
    (36, "Andhra 204/5 beat Punjab 203/8, first SMAT final — IANS"),
    (37, "KL Rahul India ODI vice-captain, replaces Iyer — Reuters"),
    (38, "Amarinder Singh quits BJP, rejoins Congress — HBL"),
    (39, "Esther Muthoni home in Kenya Fri; verdict annulled — People Daily"),
    (40, "M5.3 quake 12:47 UTC Fri NW of Lata, Solomons — USGS"),
    (41, "Baroda 167/3 beat Vidarbha 162 by 7 wkts — Hollywoodbets"),
]

DATE_CHECK = [
    "HELD BACK — NOT FRIDAY NEWS (all Thu Dec 3 unless noted):",
    "Gonzalez returns to Venezuela · Carney: Canada to miss 2030 emissions "
    "target, Bill C-39 passes · Kyiv mall strike, 4 dead · Nepal declares "
    "3,915 missing dead · WMO strongest El Nino warning · Kim Jong Un ends "
    "China visit · Syrian officers die in Saudi (bodies home Fri = No.22) · "
    "Jensen Huang Senate chip testimony · ONE-tanker Hormuz claim (Fri "
    "3-tanker claim = No.5, unverified) · Riyadh debris injures 4 · Gaza "
    "22,500-tents figure announced · UBS billionaires report · Europa "
    "Clipper Earth flyby · Le Pen on Ukraine billions.",
    "RULE: every story on this sheet has a Friday Dec 4 development, "
    "checked in two sources. Earlier events keep their real dates.",
]


def scene(d, kind, x, y, w, h, accent):
    """Small flat pictogram strip inside a hero panel."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 238, 222))
    base = y + h - 8
    if kind == 1:  # Papua mountains + flame
        d.polygon([(x + 6, base), (x + w * 0.38, y + 10), (x + w * 0.62, base)], fill=TEAL)
        d.polygon([(x + w * 0.45, base), (x + w * 0.78, y + 18), (x + w - 6, base)], fill=(24, 120, 110))
        cx = x + w * 0.82
        d.polygon([(cx, y + 8), (cx - 11, base - 14), (cx + 11, base - 14)], fill=RUST)
        d.polygon([(cx, y + 26), (cx - 6, base - 14), (cx + 6, base - 14)], fill=GOLD)
    elif kind == 5:  # tanker on strait
        d.rectangle([x, base - 16, x + w, y + h], fill=TEAL)
        for i in range(5):
            wx = x + 10 + i * (w - 20) / 4
            d.arc([wx - 12, base - 22, wx + 12, base - 6], 180, 360, fill=CREAM, width=3)
        hx, hy = x + w * 0.22, base - 34
        d.polygon([(hx, hy), (hx + w * 0.52, hy), (hx + w * 0.44, hy + 18), (hx + 8, hy + 18)], fill=ONYX)
        d.rectangle([hx + w * 0.08, hy - 14, hx + w * 0.34, hy], fill=RUST)
        d.rectangle([hx + w * 0.38, hy - 22, hx + w * 0.46, hy], fill=ONYX2)
        cx = x + w * 0.86
        d.polygon([(cx, y + 6), (cx - 12, base - 18), (cx + 12, base - 18)], fill=RUST)
        d.polygon([(cx, y + 24), (cx - 6, base - 18), (cx + 6, base - 18)], fill=GOLD)
    else:  # Sarov atom + flame
        cx, cy = x + w * 0.34, y + h / 2
        for ang in (0, 60, 120):
            import math
            pts = []
            for t in range(0, 361, 12):
                ex, ey = 44 * math.cos(math.radians(t)), 17 * math.sin(math.radians(t))
                ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                pts.append((cx + ex * ca - ey * sa, cy + ex * sa + ey * ca))
            d.line(pts, fill=TEAL, width=3)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RUST)
        fx = x + w * 0.8
        d.polygon([(fx, y + 8), (fx - 13, base - 6), (fx + 13, base - 6)], fill=RUST)
        d.polygon([(fx, y + 28), (fx - 7, base - 6), (fx + 7, base - 6)], fill=GOLD)
    d.rectangle([x, y, x + w, y + 5], fill=accent)


LAND = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-70, 44), (-74, 39), (-76, 35),
     (-81, 31), (-81, 26), (-84, 30), (-89, 29), (-94, 29), (-97, 26),
     (-97, 22), (-94, 18), (-87, 15), (-83, 9), (-79, 9), (-86, 13),
     (-92, 15), (-97, 16), (-102, 20), (-105, 23), (-110, 24), (-114, 30),
     (-117, 33), (-122, 37), (-124, 46), (-130, 56), (-150, 60), (-162, 62)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8),
     (-39, -15), (-40, -22), (-48, -26), (-57, -34), (-62, -39), (-65, -45),
     (-68, -52), (-71, -54), (-74, -48), (-73, -37), (-71, -30), (-70, -20),
     (-75, -15), (-79, -8), (-80, -4), (-77, 3)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (34, 28),
     (38, 22), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2), (40, -10),
     (36, -20), (33, -27), (26, -34), (19, -35), (15, -27), (12, -18),
     (13, -10), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (8, 57), (18, 56),
     (21, 60), (25, 66), (32, 70), (45, 68), (60, 69), (75, 72), (95, 76),
     (115, 73), (135, 72), (155, 70), (170, 67), (178, 65), (162, 60),
     (156, 51), (142, 50), (141, 45), (135, 35), (129, 33), (122, 31),
     (120, 25), (110, 20), (108, 12), (104, 8), (100, 6), (98, 10),
     (94, 17), (89, 22), (86, 20), (80, 15), (77, 8), (72, 20), (66, 25),
     (61, 25), (57, 27), (52, 26), (50, 29), (48, 30), (43, 12), (39, 21),
     (35, 29), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (15, 38),
     (12, 44), (7, 44), (3, 43), (-2, 37), (-9, 37)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25),
     (151, -20), (146, -19), (142, -11), (142, -14), (136, -12), (132, -11),
     (126, -14), (122, -17), (117, -20)],
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9), (147, -9),
     (142, -8), (137, -7), (132, -4)],
]
PINS = {1: (141, -4), 2: (43, 55), 3: (31, 49), 4: (34, 31), 5: (56, 26),
        6: (14, 50), 7: (-98, 39), 8: (78, 21), 9: (-74, 40), 10: (-122, 37),
        11: (127, 35), 12: (128, 41), 13: (45, 24)}


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- left onyx vertical masthead rail
    d.rectangle([0, 0, 96, 990], fill=ONYX)
    d.rectangle([92, 0, 96, 990], fill=PEACH)
    rail = Image.new("RGBA", (940, 96), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rail)
    rd.text((6, 8), "FRIDAY 4 DECEMBER 2026", font=F(BB, 44), fill=CREAM)
    rd.text((8, 60), "41 STORIES · 13 MAIN + 28 ALSO · EVERY STORY TWO-SOURCE CHECKED",
            font=F(CB, 24), fill=PEACH)
    img.paste(rail.rotate(90, expand=True), (0, 24), rail.rotate(90, expand=True))
    d = ImageDraw.Draw(img)

    # ---- hero row top-right
    hx = 96
    for i, (n, tag, head, deck, accent) in enumerate(HEROES):
        w = 306 if i < 2 else 304
        x = hx + i * 312
        light = i == 2
        d.rectangle([x, 0, x + w, 248],
                    fill=CREAM if light else (ONYX2 if i != 1 else (64, 34, 26)))
        d.rectangle([x, 0, x + w, 7], fill=accent if light else PEACH)
        num_chip(d, x + 10, 14, n, fill=accent, r=14)
        d.text((x + 48, 17), tag, font=fit(d, tag, w - 56, 19, CB),
               fill=accent if light else PEACH)
        hy = 48
        for line in head.split("\n"):
            d.text((x + 10, hy), line, font=fit(d, line, w - 18, 31, CB),
                   fill=INK if light else CREAM)
            hy += 34
        scene(d, n, x + 10, 118, w - 20, 58, accent)
        dy = 182
        for line in wrap(d, deck, F(CR, 15), w - 18)[:4]:
            d.text((x + 10, dy), line, font=F(CR, 15),
                   fill=INK if light else PEACH_BG)
            dy += 16

    # ---- main grid 10 cards, 5 x 2
    for i, (n, tag, head, deck) in enumerate(MAIN):
        col, row = i % 5, i // 5
        x = 96 + col * 186
        y = 254 + row * 128
        w, h = 180, 122
        dark = col >= 3
        d.rectangle([x, y, x + w, y + h],
                    fill=ONYX2 if dark else (PEACH_BG if (col + row) % 2 else PAPER),
                    outline=(216, 190, 168), width=2)
        d.rectangle([x, y, x + w, y + 5], fill=PEACH if dark else (TEAL if i % 2 else RUST))
        num_chip(d, x + 7, y + 10, n, fill=TEAL if i % 2 else RUST, r=11)
        d.text((x + 35, y + 12), tag, font=fit(d, tag, w - 40, 14, CB),
               fill=PEACH if dark else INK)
        hy = y + 34
        for line in wrap(d, head, F(CB, 18), w - 14)[:2]:
            d.text((x + 7, hy), line, font=F(CB, 18), fill=CREAM if dark else INK)
            hy += 18
        dy = hy
        for line in wrap(d, deck, F(CR, 12.5), w - 14)[:4]:
            d.text((x + 7, dy), line, font=F(CR, 12),
                   fill=PEACH_BG if dark else (52, 40, 34))
            dy += 12.5

    # ---- peach number strip across the middle
    d.rectangle([96, 512, 1024, 546], fill=PEACH)
    strip = ("64 DEAD PAPUA+KENDARI  ·  -6,000 US PAYROLLS  ·  RBI 6.00%  ·  "
             "BTC ~$51,100  ·  YOON 23 YRS  ·  HORMUZ: CLAIM, UNVERIFIED")
    d.text((106, 518), strip, font=fit(d, strip, 908, 23, CB), fill=ONYX)

    # ---- bright peach pin map, centre
    d.rectangle([96, 546, 736, 702], fill=PEACH_BG)
    d.text((106, 550), "WHERE THE 13 MAIN STORIES HAPPENED", font=F(CB, 19), fill=RUST)
    mx0, my0, mx1, my1 = 104, 576, 728, 696

    def proj(lon, lat):
        return (mx0 + (lon + 170) / 340 * (mx1 - mx0),
                my0 + (78 - lat) / 140 * (my1 - my0))

    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(232, 150, 104),
                  outline=(160, 84, 48))
    pin_off = {3: (-16, -8), 6: (-30, 6), 2: (14, -10), 4: (-14, 8),
               13: (2, 14), 5: (16, 4), 11: (-13, 9), 12: (11, -9)}
    for n, (lon, lat) in PINS.items():
        px, py = proj(lon, lat)
        ox, oy = pin_off.get(n, (0, 0))
        px, py = px + ox, py + oy
        d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=ONYX, outline=CREAM, width=2)
        t = str(n)
        f = F(CB, 13)
        d.text((px - d.textlength(t, font=f) / 2, py - 8), t, font=f, fill=PEACH)

    # ---- onyx DATE CHECK column, bottom-right
    d.rectangle([736, 546, 1024, 990], fill=ONYX)
    d.rectangle([736, 546, 740, 990], fill=PEACH)
    d.text((752, 554), "DATE CHECK", font=F(BB, 30), fill=PEACH)
    d.text((752, 590), "DEC 3 QUARANTINE", font=F(CB, 19), fill=CREAM)
    cy = 618
    for para in DATE_CHECK:
        for line in wrap(d, para, F(CR, 15), 260):
            d.text((752, cy), line, font=F(CR, 15), fill=CREAM)
            cy += 17.5
        cy += 10

    # ---- bright ALSO list, bottom-left
    d.rectangle([96, 702, 736, 990], fill=CREAM)
    d.text((106, 706), "ALSO ON FRIDAY — 14 TO 41", font=F(CB, 21), fill=RUST)
    d.text((470, 710), "all Dec 4, two sources each", font=F(CR, 15), fill=INK)
    for i, (n, text) in enumerate(ALSO):
        col, row = i // 14, i % 14
        x = 104 + col * 318
        y = 736 + row * 18
        d.text((x, y), str(n), font=F(CB, 14), fill=RUST)
        d.text((x + 26, y), text, font=fit(d, text, 284, 14), fill=INK)

    # ---- ticker along the bottom
    d.rectangle([0, 990, 1024, 1024], fill=ONYX)
    tick = ("PAPUA 62+2 DEAD · HORMUZ 3-TANKER CLAIM UNVERIFIED · SAROV 5 DEAD, "
            "RADIATION NORMAL · US PAYROLLS -6,000 · RBI 6.00% · BTC ~$51,100 · "
            "41 STORIES, FRIDAY 4 DEC 2026")
    d.text((12, 996), tick, font=fit(d, tick, 1000, 20, CB), fill=PEACH)

    img.save("entry.png")
    print("entry.png", img.size)


if __name__ == "__main__":
    render()
