#!/usr/bin/env python3
"""Render the 6 December 2026 world-news poster as a 1024x1024 PNG.

Every story below happened, or was first reported, on Sunday 6 December
2026 in some time zone (sources: Reuters, AP, BBC, The Verge, SCMP,
Japan Today, LTN). The poster is drawn from scratch with Pillow.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 24

# ---------------------------------------------------------------- fonts
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LIB = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
LIB_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# ---------------------------------------------------------------- palette
NAVY = (15, 35, 64)
NAVY_DARK = (10, 26, 48)
GOLD = (232, 184, 75)
PAPER = (251, 248, 241)
CARD = (255, 255, 255)
INK = (24, 28, 36)
MUTED = (96, 104, 116)
LINE = (214, 208, 196)
SUBLINE = (191, 208, 228)
RED = (176, 58, 46)

# ---------------------------------------------------------------- stories
# (place, headline) -- each must fit on ONE line at 15px in a 444px cell.
LEAD = [
    ("FORT HOOD, TEXAS",
     "US military executes Fort Hood gunman",
     "Nidal Hasan executed by firing squad \u2014 first US military "
     "execution since 1961."),
    ("FUJIAN, CHINA",
     "Tunnel fire kills 26",
     "A truck catches fire in an expressway tunnel in eastern China; "
     "26 people trapped inside die."),
    ("BALOCHISTAN, PAKISTAN",
     "Eight hostages killed in mine attack",
     "Militants storm Barrick\u2019s Reko Diq copper-gold mine; all seven "
     "gunmen are killed by security forces."),
]

SECTIONS = [
    ("THE AMERICAS", (31, 95, 168), [
        ("WASHINGTON", "Democrats seek curb on Trump\u2019s Iran war"),
        ("WASHINGTON", "Schumer re-elected Senate Democratic leader"),
        ("NEW YORK", "Mangione: \u2018not a hero\u2019; lawyers seek 25 years"),
        ("SAN ANTONIO", "Man shot by ICE in critical, stable state"),
        ("NEW YORK", "March over Brooklyn Bridge for slain chef"),
        ("WASHINGTON", "Bolton jailed for mishandling classified files"),
        ("CALIFORNIA", "Trump defends foreign policy at Reagan Library"),
    ]),
    ("MIDDLE EAST & WAR", (176, 58, 46), [
        ("RIYADH", "Saudi coalition hits back as Houthis threaten Riyadh"),
        ("HORMUZ", "US probes friendly fire in F-16 crash; pilot saved"),
        ("DOHA", "UN chief: Hormuz can reopen if Iran rights respected"),
        ("GAZA", "Floods swamp 22,000 tents; meningitis cases rise"),
        ("GAZA", "Israel approves pilot foreign stabilisation force"),
        ("UKRAINE", "UK spy chief: 600,000+ Russian troops killed"),
        ("UN", "Israel, Hezbollah may have committed war crimes"),
    ]),
    ("EUROPE", (46, 125, 107), [
        ("MANCHESTER", "Fans delay Utd bus; Utd beat Coventry 3\u20131"),
        ("LONDON", "Chelsea stun Liverpool 3\u20130; Palace draw 3\u20133"),
        ("LEEDS", "Calvert-Lewin nets 91st-minute winner vs Ipswich"),
        ("GLASGOW", "Celtic crush St Johnstone 5\u20131"),
        ("ATHENS", "Greece tax website knocked offline by cyber-attack"),
        ("VATICAN", "Report: nuns and friars abused by superiors"),
        ("FRENCH GUIANA", "\u2018Human zoo\u2019 victims\u2019 remains return home"),
    ]),
    ("ASIA & PACIFIC", (142, 68, 173), [
        ("BEIJING", "China tested satellite missile interception: Reuters"),
        ("ARIZONA", "TSMC breaks ground on fifth fab; Trump attends"),
        ("TAIPEI", "Premier refuses to countersign bills, 11th time"),
        ("BEIJING", "Foreign firms\u2019 China worries grow, US warns"),
        ("S. CHINA SEA", "China used water cannon on Philippine boat"),
        ("JAPAN", "Magnitude 4.6 quake strikes off Japan at dawn"),
        ("KATHMANDU", "Nepal flood survivors seethe as aid lags"),
    ]),
    ("MARKETS & TECH", (183, 121, 31), [
        ("BITCOIN", "Slides to two-year low near $42,000"),
        ("GOLD", "Climbs past $3,740 as investors flee crypto"),
        ("NVIDIA", "Delays quarterly filing; CEO under investigation"),
        ("AI SAFETY", "OpenAI, Anthropic find flaws in web cryptography"),
        ("WASHINGTON", "US employers cut 6,000 jobs in November"),
        ("TECH", "Big Tech backs NSA post-quantum encryption push"),
        ("OIL", "Crude falls about 3% despite Hormuz tension"),
    ]),
    ("AFRICA, SPORT & SCIENCE", (47, 107, 47), [
        ("BANJUL", "Gambians vote with marbles; Barrow seeks 3rd term"),
        ("SALY", "Senegal face Morocco in beach soccer final today"),
        ("CLIMATE", "Nov. first month 2\u00b0C above pre-industrial levels"),
        ("BOTSWANA", "\u2018Botswana Star\u2019 diamond begins world tour"),
        ("EL SALVADOR", "Ib\u00e1\u00f1ez elected Olympic equestrian chief"),
        ("USA", "Flu cases surge after holiday gatherings"),
        ("SAROV", "Five killed in fire at Russian nuclear centre"),
    ]),
]


def wrap(text, fnt, width):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, cx, cy, r, colour):
    """Simple stylised globe: circle, meridians, a few region dots."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=colour, width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=colour, width=2)
    d.line([cx - r, cy, cx + r, cy], fill=colour, width=2)
    d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], outline=colour, width=2)
    for dx, dy in [(-12, -8), (10, -14), (14, 10), (-14, 12)]:
        d.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                  fill=colour)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------- header
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    draw_globe(d, 62, 58, 32, GOLD)

    f_kicker = font(DEJAVU_B, 15)
    f_date = font(DEJAVU_B, 54)
    f_sub = font(DEJAVU, 18)
    kicker = "THE WORLD IN ONE DAY  \u2022  WORLD NEWS"
    d.text((W / 2, 14), kicker, font=f_kicker, fill=GOLD, anchor="mt")
    d.text((W / 2, 36), "SUNDAY 6 DECEMBER 2026", font=f_date,
           fill=(255, 255, 255), anchor="mt")
    d.text((W / 2, 94), "45 stories from every continent \u2014 all reported on this day",
           font=f_sub, fill=SUBLINE, anchor="mt")

    # ---------------------------------------------------------- lead cards
    f_tag = font(LIB_B, 12)
    f_head = font(LIB_B, 20)
    f_body = font(LIB, 14)
    card_w, card_h, gap = 320, 120, 8
    y0 = 132
    for i, (place, headline, detail) in enumerate(LEAD):
        x0 = MARGIN + i * (card_w + gap)
        accent = RED if i != 1 else NAVY
        d.rounded_rectangle([x0, y0, x0 + card_w, y0 + card_h], radius=6,
                            fill=CARD, outline=LINE, width=1)
        d.rectangle([x0 + 6, y0, x0 + card_w - 6, y0 + 5], fill=accent)
        d.text((x0 + 14, y0 + 12), "TOP STORY \u2014 " + place, font=f_tag,
               fill=accent)
        lines = wrap(headline, f_head, card_w - 28)
        yy = y0 + 32
        for ln in lines[:2]:
            d.text((x0 + 14, yy), ln, font=f_head, fill=INK)
            yy += 23
        for ln in wrap(detail, f_body, card_w - 28):
            if yy + 16 > y0 + card_h - 4:
                break
            d.text((x0 + 14, yy), ln, font=f_body, fill=MUTED)
            yy += 18

    # ---------------------------------------------------------- sections
    f_sec = font(LIB_B, 17)
    f_place = font(LIB_B, 15)
    f_story = font(LIB, 15)
    f_story_small = font(LIB, 13)
    f_place_small = font(LIB_B, 13)
    cell_w, cell_h = 482, 228
    sx0, sy0 = MARGIN, 264
    for idx, (title, colour, stories) in enumerate(SECTIONS):
        col, row = idx % 2, idx // 2
        x0 = sx0 + col * (cell_w + 12)
        y1 = sy0 + row * (cell_h + 12)
        d.rounded_rectangle([x0, y1, x0 + cell_w, y1 + cell_h], radius=6,
                            fill=CARD, outline=LINE, width=1)
        d.rounded_rectangle([x0, y1, x0 + cell_w, y1 + 32], radius=6,
                            fill=colour)
        d.rectangle([x0, y1 + 20, x0 + cell_w, y1 + 32], fill=colour)
        d.text((x0 + 14, y1 + 7), title, font=f_sec, fill=(255, 255, 255))
        yy = y1 + 32
        for place, text in stories:
            full_w = (f_place.getlength(place)
                      + f_story.getlength(" \u2014 " + text))
            fp, fs = f_place, f_story
            if full_w > cell_w - 46:
                fp, fs = f_place_small, f_story_small
            d.ellipse([x0 + 14, yy + 10, x0 + 22, yy + 18], fill=colour)
            d.text((x0 + 30, yy + 5), place, font=fp, fill=colour)
            pw = fp.getlength(place)
            d.text((x0 + 30 + pw + 4, yy + 5), "\u2014 " + text, font=fs,
                   fill=INK)
            yy += 27

    # ---------------------------------------------------------- footer
    f_foot = font(LIB, 13)
    d.text((W / 2, 978),
           "Sources: Reuters, AP, BBC, The Verge, SCMP, Japan Today, LTN \u2014 6 December 2026",
           font=f_foot, fill=MUTED, anchor="mt")
    d.text((W / 2, 996),
           "Every story above happened, or was first reported, on Sunday 6 December 2026.",
           font=f_foot, fill=MUTED, anchor="mt")

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
