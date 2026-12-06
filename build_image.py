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
STRIP = "40 DATED REPORTS  •  MARKETS  •  WAR  •  ELECTIONS  •  DISASTER"

LEAD = {
    "kicker": "MARKETS — CRYPTO ROUT",
    "headline": "Bitcoin sinks to $40,800",
    "facts": [
        "BTC plunged to $40,811 on Saturday, its lowest since January 2024, then closed at $43,079 — the lowest close since February 2024.",
        "$1.92bn in crypto positions liquidated Saturday after a record $3.76bn Friday; realised losses hit a record $4bn on 3 Dec amid NSA encryption warnings.",
        "Down about 64% from October 2025's ~$126,000 high and 27.7% in December alone; Sunday trade steadied near $45,000.",
    ],
    "chart_title": "BTC/USD — late Nov to 5 Dec",
    "chart": [("30 Nov", 60473), ("2 Dec", 58935), ("3 Dec", 52853),
              ("4 Dec", 45500), ("5 Dec", 43079)],
    "chart_note": "5 Dec close; intraday low $40,811. Dashed: $50,000.",
}

CARDS = [
    {"tag": "WAR", "place": "KYIV, UKRAINE", "color": ACCENT,
     "headline": "12 killed as Russia strikes Kyiv, Dnipro",
     "fact": "Kyiv: 2 dead, 17 hurt. Ballistic missiles hit the capital and Kaniv hydro plant; all 25 cruise missiles downed, 123 drones launched.",
     "dateline": "Night of 4–5 Dec"},
    {"tag": "DISASTER", "place": "FUDING, CHINA", "color": (200, 110, 20),
     "headline": "Tunnel inferno kills 26 bus passengers",
     "fact": "Truck tyre fire trapped 58 vehicles in the Jikeng Tunnel; 22 dead at the scene, 4 in hospital, 10 injured. Five detained.",
     "dateline": "Night 4–5 Dec; toll Sat"},
    {"tag": "ELECTION", "place": "BANJUL, GAMBIA", "color": GOLD,
     "headline": "Barrow closes in on third term",
     "fact": "49.9% (164,694) vs Darboe 27.9% with 64% counted Sun 10:00 GMT. 1.15m voters, marble ballots, no runoff.",
     "dateline": "Voted Sat; count Sun"},
    {"tag": "EXECUTION", "place": "FORT HOOD, TEXAS", "color": NAVY,
     "headline": "Hasan executed by firing squad",
     "fact": "First US military execution since 1961, first firing squad since WWII. Dead 13:17 CT; Supreme Court rejected the last stay.",
     "dateline": "Sat 5 Dec"},
    {"tag": "ECONOMY", "place": "NEW DELHI", "color": (30, 110, 70),
     "headline": "India hikes rates 50bp to 6.00%",
     "fact": "Biggest rise since Sep 2022 (5–1 vote) vs 6.09% inflation; FY27 growth forecast lifted to 7.5%.",
     "dateline": "In force 5 Dec"},
]

WIRE = [
    ("HORMUZ", "IRGC claims 5 tankers exploded Sat eve + US vessel seized. Unverified."),
    ("HORMUZ", "US F-16 crashes near strait Fri night; pilot rescued by drone; Pentagon suspects Iranian missile."),
    ("WASHINGTON", "CENTCOM: 2nd Iranian mine drone destroyed in a week; lanes clear."),
    ("GAZA", "Third storm floods 11,130 more tents Sat; 103,630 hit since 7 Nov, 220,000 affected."),
    ("ZAPORIZHZHIA", "IAEA-brokered truce restores plant power Sat 17:46 after 28th blackout."),
    ("BRUSSELS", "EU pays Ukraine €1.79bn for drones, ammo and SAMP/T air defence."),
    ("PARIS", "Allies meet to tighten Russia “shadow fleet” sanctions."),
    ("LUGANO", "OSCE ends ministerial without 2027 chair; Norway floated."),
    ("VIENNA", "Austria to extend conscription 6→9 months from 2027."),
    ("SAROV", "IAEA told blast was non-nuclear explosives accident; radiation normal; 5 dead."),
    ("MOSCOW", "Russia says “massive strike” hit military-industrial sites in Kyiv, Cherkasy."),
    ("KYIV", "US EUCOM chief visits Kyiv for security-guarantee talks."),
    ("NEW YORK", "Nvidia −7.8% to $138.81; Nasdaq −2.37% to 24,186.78."),
    ("NEW YORK", "OpenAI revenue stalls ~$50bn, ~20% below target (WSJ)."),
    ("NEW YORK", "Nvidia delays SEC filing over control weaknesses; −2% after hours."),
    ("WASHINGTON", "Funding expires 11 Dec; Senate tees up stopgap + defence bill."),
    ("WASHINGTON", "Trump: Putin not expected at Miami G20 (14–15 Dec); Xi meeting looms."),
    ("CALIFORNIA", "Hegseth keynotes Reagan Defense Forum Sat, minutes after Hasan confirmed dead."),
    ("FORT HOOD", "Army filmed the firing-squad execution “for archival purposes”."),
    ("VANDENBERG", "Falcon 9 launches NROL-132 spy satellites Sat 21:00 UTC; booster lands, 21st flight."),
    ("GENEVA", "Chess: Sindarov leads Gukesh 5.5–3.5; Game 10 Sunday, 2 pts from 5 needed."),
    ("GENEVA", "WMO: record El Niño, strongest since 1950, to last into 2027."),
    ("PAPUA", "Unrest toll 64 dead, 11,111 displaced; Wamena cleanup begins Sat."),
    ("BALI", "Prabowo pitches $194bn project pipeline; $50bn for five smart cities."),
    ("KUNO", "Botswana cheetah bears 4 cubs; India's cheetahs reach 66."),
    ("NAGPUR", "Probe ordered after 4 tigers found dead in sanctuary in two days."),
    ("NEW DELHI", "Gagan Narang takes over as Indian Olympic Association president unopposed."),
    ("TOKYO", "Nikkei −2.6% Fri as crypto crash revives AI fears; SoftBank −8%."),
    ("BEIJING", "Kim home after first China state visit since 1982; Xi pledges firm support."),
    ("LONDON", "Chelsea 3–0 ten-man Liverpool; Brentford 1–1 Man City; Man Utd 3–1 Coventry."),
    ("BIRMINGHAM", "Villa 3–3 Palace thriller; Leeds beat Ipswich 2–1."),
    ("BARCELONA", "Barça 4–1 Celta; Raphinha's 100th club goal; nine points clear."),
    ("FROSINONE", "Inter recover from 4–1 down to draw 4–4; Napoli lose 0–1 to Lecce."),
    ("LAGOS", "CAF publishes voting: Hakimi 535 pts, 307 clear of Mané."),
]

FOOTER = ("All items happened or were first reported on 5 December 2026 (late 4 Dec developments first reported 5 Dec included); "
          "Sunday 6 Dec count and price updates to Saturday stories are marked as such. Sources: Reuters, AP, CNN, WSJ, Xinhua, IAEA, European Commission, CoinMarketCap, FIDE, national reports.")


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
    lo, hi = 38000, 64000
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
    draw.text((lx - 72, ly + 8), "$43,079", font=font(SANS_B, 15), fill=ACCENT)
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
    d.text((x0, y), "THE WIRE — 34 MORE DATED REPORTS", font=font(SANS_B, 15), fill=NAVY)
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
