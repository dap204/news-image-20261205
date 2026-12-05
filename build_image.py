#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Story text lives in the LEAD / CARDS / WIRE blocks below so a refresh can
swap facts without touching layout code. Run: python3 build_image.py
Writes entry.png next to this script. Deterministic: no randomness, no clock.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
MARGIN = 30
BG = (247, 242, 230)
INK = (20, 20, 20)
MUTED = (92, 86, 76)
ACCENT = (179, 32, 44)
NAVY = (27, 58, 92)
GOLD = (176, 132, 16)
PANEL = (255, 253, 247)
RULE = (20, 20, 20)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

DATE_LINE = "Saturday, 5 December 2026"
SUBTITLE = "WORLD NEWS — ONE DAY IN ONE IMAGE"
STRIP = "38 DATED REPORTS  •  MARKETS  •  WAR  •  ELECTIONS  •  CHESS"

LEAD = {
    "kicker": "MARKETS — CRYPTO ROUT",
    "headline": "Bitcoin crashes through $50,000",
    "facts": [
        "BTC fell to $45,256 in early 5 Dec trading, down 14.5% on the day — its first break below $50,000 since August 2024.",
        "The rout capped a brutal week: over $1bn liquidated on 3 Dec and a record $4bn in realised losses, as NSA encryption warnings rattled holders.",
        "Crypto fear hit a record low with Bitcoin ~60% below October 2025's ~$126,000 high, while the AI-stock selloff spread.",
    ],
    "chart_title": "BTC/USD — late Nov to 5 Dec",
    "chart": [("30 Nov", 60473), ("2 Dec", 58935), ("3 Dec", 52853),
              ("4 Dec", 52190), ("5 Dec*", 45256)],
    "chart_note": "*5 Dec early UTC. Dashed line: $50,000.",
}

CARDS = [
    {"tag": "WAR", "place": "KYIV, UKRAINE", "color": ACCENT,
     "headline": "25 dead as strikes hit capital",
     "fact": "Strikes damaged Germany's Kyiv embassy; Berlin summoned Moscow's envoy. UN: most intense attacks since 2022.",
     "dateline": "Reported 5 Dec"},
    {"tag": "RUSSIA", "place": "SAROV", "color": NAVY,
     "headline": "Blast kills 5 at nuclear arms centre",
     "fact": "Gunpowder detonated in conventional-munitions work 250 miles east of Moscow. Radiation normal, fire contained.",
     "dateline": "Blast Thu eve · reported 5 Dec"},
    {"tag": "ELECTION", "place": "BANJUL, GAMBIA", "color": GOLD,
     "headline": "Gambia votes: Barrow seeks third term",
     "fact": "1,146,474 voters, 1,773 stations, marble ballots, no runoff. Darboe and Bensouda challenge.",
     "dateline": "Polls 5 Dec, 08:00–17:00 GMT"},
    {"tag": "ECONOMY", "place": "NEW DELHI", "color": (30, 110, 70),
     "headline": "India hikes rates 50bp to 6.00%",
     "fact": "Biggest rise since Sep 2022 vs 6.09% inflation; FY27 growth forecast lifted to 7.5%.",
     "dateline": "In force 5 Dec"},
    {"tag": "CHESS", "place": "GENEVA", "color": (90, 60, 140),
     "headline": "Sindarov still leads Gukesh 5.5–3.5",
     "fact": "Game 9 drew in 41 moves after a time scramble. Five games left; play resumes Sunday.",
     "dateline": "Rest day Sat 5 Dec"},
]

WIRE = [
    ("HORMUZ", "Iran says 3 tankers hit mines; 2 turn back. Unverified."),
    ("WASHINGTON", "US downs 2nd Iranian mine drone in 5 days; 163 ships turned back."),
    ("GAZA", "Storms flood camps; 20,000+ tents hit, sites declared disaster areas."),
    ("BEIRUT", "Grenade attack injures soldiers amid Hezbollah protests."),
    ("NEW YORK", "Nvidia −7.8% to $138.81; Nasdaq −2.37% to 24,186.78."),
    ("NEW YORK", "OpenAI revenue stalls ~$50bn, ~20% below target (WSJ)."),
    ("NEW DELHI", "Women's reservation + delimitation bills pass, 177 in favour."),
    ("KUNO", "Cheetah births 4 cubs; India's total reaches 66."),
    ("NAGPUR", "4 tigers found dead in sanctuary; poisoning suspected."),
    ("BEIJING", "Kim ends state visit; first by N. Korean leader since 1982."),
    ("BRUSSELS", "EU sends €1.79bn to Ukraine for drones & air defence."),
    ("PARIS", "~40 nations meet on Russian “shadow fleet” sanctions."),
    ("KYIV", "Ukraine hits Stavropol plant; Kherson & Odesa lose power, heat."),
    ("ZAPORIZHZHIA", "Russia proposes 5 Dec ceasefire to fix plant power line."),
    ("FORT HOOD", "Court clears Hasan firing-squad execution Sat 1pm CT."),
    ("WASHINGTON", "Funding expires 11 Dec; Senate races to avert shutdown."),
    ("WASHINGTON", "Tougher stock-trading ban filed for officials & justices."),
    ("VANDENBERG", "Falcon 9 to launch NROL-132 Sat 11:48am–2:48pm PT."),
    ("DHAKA", "ADB approves $350m education package for Bangladesh."),
    ("HORN OF AFRICA", "UN seeks $2.8bn to fight hunger and famine risk."),
    ("GENEVA", "WMO: powerful El Niño may persist into 2027."),
    ("PARIS", "Macron: don't cut youth hiring over AI."),
    ("VIENNA", "Austria to extend conscription from 6 to 9 months."),
    ("LUGANO", "OSCE ends without deal on 2027 chair."),
    ("BALI", "Prabowo pitches $50bn smart cities; $194bn pipeline."),
    ("PAPUA", "38+ killed, 9,172 displaced; Amnesty seeks probe."),
    ("LAGOS", "Hakimi retains CAF Player of the Year award."),
    ("PRETORIA", "122 bodies found at funeral-linked sites."),
    ("BOLOGNA", "Bologna 1–0 Roma; Bayern 1–0 Paderborn."),
    ("TOULOUSE", "PSG 2–0; Galatasaray 3–2; Al Nassr 1–0."),
    ("DAMASCUS", "Syria refuses Assad-era debts to Russia, Iran."),
    ("TOKYO", "Japan plans homegrown atomic-clock network."),
]

FOOTER = ("All items happened or were first reported on 5 December 2026 (late 4 Dec developments first reported 5 Dec included). "
          "Sources: Reuters, WSJ, CNN, CoinDesk, PANews, Chess.com, European Commission, UN agencies, national reports.")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, x, y, fnt, max_w, fill, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def draw_chart(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=RULE, width=2)
    pad = 12
    draw.text((x + pad, y + 8), LEAD["chart_title"], font=font(SANS_B, 13), fill=NAVY)
    pts = LEAD["chart"]
    vals = [v for _, v in pts]
    lo, hi = 40000, 64000
    cx0, cy0 = x + pad + 6, y + 36
    cx1, cy1 = x + w - pad - 4, y + h - 44
    # $50k dashed line
    y50 = cy1 - (50000 - lo) / (hi - lo) * (cy1 - cy0)
    dash = 8
    xx = cx0
    while xx < cx1:
        draw.line([xx, y50, min(xx + dash, cx1), y50], fill=ACCENT, width=2)
        xx += dash * 2
    draw.text((cx0 + 2, y50 - 17), "$50k line", font=font(SANS_B, 11), fill=ACCENT)
    coords = []
    for i, (label, v) in enumerate(pts):
        px = cx0 + i * (cx1 - cx0) / (len(pts) - 1)
        py = cy1 - (v - lo) / (hi - lo) * (cy1 - cy0)
        coords.append((px, py))
    draw.line(coords, fill=NAVY, width=4)
    for (px, py), (label, v) in zip(coords, pts):
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=ACCENT, outline=PANEL, width=2)
        lw = draw.textlength(label, font=font(SANS, 11))
        lx2 = min(max(px - lw / 2, x + pad), x + w - pad - lw)
        draw.text((lx2, cy1 + 6), label, font=font(SANS, 11), fill=MUTED)
    lx, ly = coords[-1]
    draw.text((lx - 72, ly + 8), "$45,256", font=font(SANS_B, 15), fill=ACCENT)
    draw.text((x + pad, y + h - 18), LEAD["chart_note"], font=font(SANS, 10), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN
    inner = x1 - x0

    # Masthead
    y = 22
    d.line([x0, y, x1, y], fill=RULE, width=4)
    y += 10
    d.text(((W - d.textlength(SUBTITLE, font=font(SANS_B, 15))) / 2, y),
           SUBTITLE, font=font(SANS_B, 15), fill=ACCENT)
    y += 24
    d.text(((W - d.textlength(DATE_LINE, font=font(SERIF_B, 43))) / 2, y),
           DATE_LINE, font=font(SERIF_B, 43), fill=INK)
    y += 54
    d.line([x0, y, x1, y], fill=RULE, width=2)
    y += 8
    d.text(((W - d.textlength(STRIP, font=font(SANS_B, 13))) / 2, y),
           STRIP, font=font(SANS_B, 13), fill=NAVY)
    y += 22
    d.line([x0, y, x1, y], fill=RULE, width=1)

    # Lead
    y += 14
    lead_top = y
    chart_w = 330
    text_w = inner - chart_w - 22
    d.text((x0, y), LEAD["kicker"], font=font(SANS_B, 14), fill=ACCENT)
    y += 20
    y = draw_wrapped(d, LEAD["headline"], x0, y, font(SERIF_B, 37), text_w, INK, 41)
    y += 4
    for fact in LEAD["facts"]:
        d.rectangle([x0, y + 5, x0 + 8, y + 13], fill=ACCENT)
        y = draw_wrapped(d, fact, x0 + 16, y, font(SANS, 14), text_w - 16, INK, 18)
        y += 5
    draw_chart(d, x1 - chart_w, lead_top, chart_w, 204)
    y = max(y, lead_top + 204) + 10
    d.line([x0, y, x1, y], fill=RULE, width=2)

    # Cards: 5 across
    y += 12
    gap = 10
    cw = (inner - gap * 4) / 5
    card_h = 188
    for i, c in enumerate(CARDS):
        cx = x0 + i * (cw + gap)
        d.rectangle([cx, y, cx + cw, y + card_h], fill=PANEL, outline=RULE, width=1)
        d.rectangle([cx, y, cx + cw, y + 8], fill=c["color"])
        cy = y + 13
        d.text((cx + 8, cy), c["tag"], font=font(SANS_B, 11), fill=c["color"])
        cy += 15
        d.text((cx + 8, cy), c["place"], font=font(SANS_B, 11), fill=MUTED)
        cy += 17
        cy = draw_wrapped(d, c["headline"], cx + 8, cy, font(SERIF_B, 15), cw - 16, INK, 18)
        cy += 3
        draw_wrapped(d, c["fact"], cx + 8, cy, font(SANS, 11), cw - 16, INK, 14)
        d.line([cx + 8, y + card_h - 24, cx + cw - 8, y + card_h - 24], fill=(210, 202, 184), width=1)
        d.text((cx + 8, y + card_h - 19), c["dateline"], font=font(SANS_B, 10), fill=MUTED)
    y += card_h + 10
    d.line([x0, y, x1, y], fill=RULE, width=2)

    # Wire: 3 columns
    y += 9
    d.text((x0, y), "THE WIRE — 32 MORE DATED REPORTS", font=font(SANS_B, 15), fill=NAVY)
    y += 21
    cols = 3
    col_gap = 18
    col_w = (inner - col_gap * (cols - 1)) / cols
    per_col = (len(WIRE) + cols - 1) // cols
    wire_f = font(SANS, 11)
    wire_b = font(SANS_B, 11)
    for ci in range(cols):
        cx = x0 + ci * (col_w + col_gap)
        cy = y
        for place, fact in WIRE[ci * per_col:(ci + 1) * per_col]:
            text = f"{place} — {fact}"
            lines = wrap(d, text, wire_f, col_w)
            for li, line in enumerate(lines):
                if li == 0:
                    # bold place prefix on first line
                    prefix = place + " — "
                    d.text((cx, cy), prefix, font=wire_b, fill=INK)
                    rest = line[len(prefix):] if line.startswith(prefix) else line
                    if rest:
                        d.text((cx + d.textlength(prefix, font=wire_b), cy), rest, font=wire_f, fill=INK)
                else:
                    d.text((cx, cy), line, font=wire_f, fill=INK)
                cy += 13
            cy += 4
            d.line([cx, cy - 2, cx + col_w, cy - 2], fill=(210, 202, 184), width=1)

    # Footer
    fy = H - 50
    d.line([x0, fy, x1, fy], fill=RULE, width=2)
    draw_wrapped(d, FOOTER, x0, fy + 8, font(SANS, 11), inner, MUTED, 14)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    total = 1 + len(CARDS) + len(WIRE)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {os.path.getsize(out)} bytes, {total} dated items")


if __name__ == "__main__":
    main()
