"""Builds the green-bar printouts in the README: the journal at the top (journal-light/dark.svg)
and one slip per project (slips/<name>-light/dark.svg).

Edit ENTRIES / TOTALS / RUN_DATE / SLIPS below, then run:  python assets/build_journal.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

RUN_DATE = "14-DEC-2026"

# date, entry (keep under ~42 chars), account, result (keep under ~14 chars)
ENTRIES = [
    ("2026-01", "JOINED WISEFOLIO FOUNDING TEAM", "WORK", "800+ COMPANIES"),
    ("2026-04", "YFINANCE #2780, INTERVAL IGNORED YEAR", "OSS", "26K STARS"),
    ("2026-07", "EDGARTOOLS #899, S-3 SECTIONS", "OSS", "+3,313 LINES"),
    ("2026-07", "DART-DECIMAL #123, CARRY BUG", "OSS", "-1 DIGIT"),
    ("2026-07", "SUPABASE-PY #1530 AND #1534", "OSS", "2 MERGED"),
    ("2026-08", "SHIPPED NEEDLE FOR YOUTUBE", "SHIP", "753 USERS/WK"),
    ("2026-10", "RECON, RESEARCH THAT CHECKS ITSELF", "HACK", "43% STRUCK"),
    ("2026-11", "LEASH, SPENDING LIMITS FOR AI AGENTS", "HACK", "277 TESTS"),
    ("2026-11", "RECEIPTS, FEES FOUND ON-DEVICE", "SHIP", "GEMINI NANO"),
    ("2026-12", "COVER SET, SHOOT PLANNER FOR JIRA", "SHIP", "JIRA + ROVO"),
]

TOTALS = [
    ("MERGED PULL REQUESTS", "7"),
    ("PROJECTS SHIPPED", "5"),
    ("HACKATHONS WON", "2"),
]

THEMES = {
    "light": dict(paper="#FBFCF7", band="#D6E8D2", ink="#232B25", faint="#8FA391", perf="#C9D3C6"),
    "dark": dict(paper="#DDE3DA", band="#C2D5BF", ink="#1C221E", faint="#7E9180", perf="#B7C2B4"),
}

# 5x7 letters for the banner, printed with the letter itself like a line-printer job banner
GLYPHS = {
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
}
BANNER = "JOHN KEVIN"

W = 1000
TOP = 22
LH = 26          # one printed line
FS = 16          # body font size
X_DATE, X_ENTRY, X_ACCT, X_RES = 70, 170, 640, 930
STRIP = 44       # tractor-feed strip width
MONO = "ui-monospace, SFMono-Regular, 'Cascadia Mono', Consolas, 'Liberation Mono', Menlo, monospace"
STEP = 0.075     # seconds between printed lines


def build(theme: str) -> str:
    c = THEMES[theme]
    rows = 25
    H = TOP * 2 + rows * LH
    out = []
    line_no = 0

    def y_of(row):  # text baseline for a row
        return TOP + row * LH + 18

    def printed(row, body):
        nonlocal line_no
        d = round(0.15 + line_no * STEP, 3)
        line_no += 1
        out.append(f'<g class="p" style="animation-delay:{d}s">{body}</g>')

    def t(x, row, s, anchor="start", weight=None, size=None, fill=None):
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        w = f' font-weight="{weight}"' if weight else ""
        z = f' font-size="{size}"' if size else ""
        f = f' fill="{fill}"' if fill else ""
        return f'<text x="{x}" y="{y_of(row)}"{a}{w}{z}{f}>{escape(s)}</text>'

    # paper, green bands, tractor holes (holes are cut out so the page shows through)
    out.append(f'<mask id="holes"><rect width="{W}" height="{H}" fill="#fff"/>')
    for i in range(int(H // 39) + 1):
        cy = 20 + i * 39
        if cy > H - 10:
            break
        out.append(f'<circle cx="22" cy="{cy}" r="6.5" fill="#000"/><circle cx="{W - 22}" cy="{cy}" r="6.5" fill="#000"/>')
    out.append("</mask>")
    out.append(f'<g mask="url(#holes)"><rect width="{W}" height="{H}" rx="3" fill="{c["paper"]}"/>')
    for r in range(1, rows, 6):
        out.append(f'<rect x="{STRIP}" y="{TOP + r * LH}" width="{W - 2 * STRIP}" height="{3 * LH}" fill="{c["band"]}"/>')
    out.append("</g>")
    for x in (STRIP, W - STRIP):
        out.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{c["perf"]}" stroke-width="1" stroke-dasharray="2 5"/>')

    out.append(f'<g font-family="{MONO}" font-size="{FS}" fill="{c["ink"]}">')

    # row 0: report header
    printed(0, t(X_DATE, 0, "JK-GL01", weight=700)
            + t(W / 2, 0, "GENERAL JOURNAL OF WORK", anchor="middle", weight=700)
            + t(X_RES, 0, "PAGE 001", anchor="end", weight=700))

    # rows 1-4: banner, each pixel printed with its own letter
    cell_w, cell_h, bx, by = 10, 11, X_DATE, TOP + LH + 1
    for py in range(7):
        parts = []
        col = 0
        for ch in BANNER:
            if ch == " ":
                col += 3
                continue
            for px, on in enumerate(GLYPHS[ch][py]):
                if on == "#":
                    cx = bx + (col + px) * cell_w + cell_w / 2
                    parts.append(f'<text x="{cx}" y="{by + py * cell_h + 10}" text-anchor="middle">{ch}</text>')
            col += 6
        meta = {
            1: ("USER", "GOTTOSTARTSOMEWHERE"),
            3: ("LOC", "CHENNAI, INDIA"),
            5: ("RUN", RUN_DATE),
        }.get(py)
        if meta:
            yy = by + py * cell_h + 10
            parts.append(f'<text x="700" y="{yy}" font-size="12" font-weight="400" fill="{c["faint"]}">{meta[0]}</text>'
                         f'<text x="744" y="{yy}" font-size="12" font-weight="400">{escape(meta[1])}</text>')
        printed(None, f'<g font-size="14" font-weight="700">{"".join(parts)}</g>')

    printed(4, t(X_DATE, 4, "BACKEND ENGINEER. PAYMENTS, LEDGERS AND THE DATA PIPELINES UNDER THEM."))

    # column heads + dashed rules
    printed(6, t(X_DATE, 6, "DATE", weight=700) + t(X_ENTRY, 6, "ENTRY", weight=700)
            + t(X_ACCT, 6, "ACCT", weight=700) + t(X_RES, 6, "RESULT", anchor="end", weight=700))
    yr = TOP + 7 * LH + 13
    dash = f'stroke="{c["ink"]}" stroke-width="1.4" stroke-dasharray="7 3"'
    printed(7, f'<line x1="{X_DATE}" y1="{yr}" x2="{X_DATE + 66}" y2="{yr}" {dash}/>'
               f'<line x1="{X_ENTRY}" y1="{yr}" x2="{X_ACCT - 40}" y2="{yr}" {dash}/>'
               f'<line x1="{X_ACCT}" y1="{yr}" x2="{X_ACCT + 40}" y2="{yr}" {dash}/>'
               f'<line x1="{X_RES - 140}" y1="{yr}" x2="{X_RES}" y2="{yr}" {dash}/>')

    # journal entries
    for i, (d, e, a, r) in enumerate(ENTRIES):
        row = 8 + i
        printed(row, t(X_DATE, row, d) + t(X_ENTRY, row, e) + t(X_ACCT, row, a) + t(X_RES, row, r, anchor="end"))

    # rule above totals, totals, double rule under them
    yt = TOP + 18 * LH + 13
    printed(18, f'<line x1="{X_RES - 140}" y1="{yt}" x2="{X_RES}" y2="{yt}" {dash}/>')
    for i, (label, val) in enumerate(TOTALS):
        row = 19 + i
        printed(row, t(X_ENTRY, row, label) + t(X_RES, row, val, anchor="end", weight=700))
    yd = TOP + 22 * LH + 6
    printed(22, f'<line x1="{X_RES - 140}" y1="{yd}" x2="{X_RES}" y2="{yd}" stroke="{c["ink"]}" stroke-width="1.4"/>'
                f'<line x1="{X_RES - 140}" y1="{yd + 4}" x2="{X_RES}" y2="{yd + 4}" stroke="{c["ink"]}" stroke-width="1.4"/>')

    printed(23, t(X_DATE, 23, "OPEN TO BACKEND ROLES, REMOTE OR IN CHENNAI. CONTACT DETAILS BELOW."))
    printed(24, t(W / 2, 24, "*** END OF REPORT ***", anchor="middle", weight=700))
    out.append("</g>")

    style = (
        "<style>"
        ".p{opacity:0;animation:pr .01s steps(1,end) forwards}"
        "@keyframes pr{to{opacity:1}}"
        "@media (prefers-reduced-motion:reduce){.p{opacity:1;animation:none}}"
        "</style>"
    )
    desc = ("A green-bar line-printer report titled General journal of work, John Kevin. "
            "Entries: " + "; ".join(f"{d} {e.lower()} ({r.lower()})" for d, e, _, r in ENTRIES) + ". "
            + "; ".join(f"{l.lower()}: {v}" for l, v in TOTALS) + ".")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-labelledby="t d"><title id="t">John Kevin, general journal of work</title>'
            f'<desc id="d">{escape(desc)}</desc>{style}{"".join(out)}</svg>')


# file name, number, kind, title, two description lines (keep under ~42 chars),
# three (label, value) facts, and what the slip links to
SLIPS = [
    ("needle", "01", "SHIP", "NEEDLE FOR YOUTUBE",
     ["SEARCH FOR THE PARTS OF YOUTUBE THAT", "HAVE NONE: HISTORY, WATCH LATER, CHANNELS."],
     [("WEEKLY USERS", "753"), ("LANGUAGES", "51"), ("SERVERS", "NONE")], "CHROME WEB STORE"),
    ("leash", "02", "HACK", "LEASH",
     ["SPENDING LIMITS FOR AI AGENTS THAT PAY", "THROUGH PAYPAL. CATCHES SPLIT CHARGES."],
     [("TESTS", "277"), ("SCRIPTED ATTACKS", "316"), ("FLOATS TOUCHING MONEY", "0")], "LIVE DEMO"),
    ("recon", "03", "HACK", "RECON",
     ["RESEARCHES A COMPANY, THEN A JUDGE MODEL", "STRIKES CLAIMS ITS SOURCES DON'T BACK."],
     [("CLAIMS CHECKED", "431"), ("STRUCK OR CORRECTED", "43%"), ("COST PER CHECK", "$0.06")], "DEVPOST"),
    ("receipts", "04", "SHIP", "RECEIPTS",
     ["EVERY PLATFORM AND DELIVERY FEE FROM A", "YEAR OF ORDERS, READ ON YOUR LAPTOP."],
     [("MODEL", "GEMINI NANO"), ("FACTS SENT TO CLOUD", "14"), ("ORDERS UPLOADED", "0")], "CHROME WEB STORE"),
    ("cover-set", "05", "SHIP", "COVER SET",
     ["PLANS A FILM SHOOT IN JIRA FROM THE", "SCRIPT, AND REPLANS WHEN THE DAY BREAKS."],
     [("PLATFORM", "ATLASSIAN FORGE"), ("WAYS OUT PER REPLAN", "UP TO 3"), ("MARKETPLACE", "IN REVIEW")], "DOCS"),
    ("ledger-api", "06", "BUILD", "LEDGER API",
     ["DOUBLE-ENTRY PAYMENT LEDGER. BALANCES", "HOLD UNDER CONCURRENT WRITES."],
     [("STACK", "FASTAPI, POSTGRES"), ("DOUBLE POSTS ON RETRY", "0"), ("WEBHOOKS", "HMAC-SIGNED")], "CODE"),
]


def build_slip(theme, slip):
    _, no, kind, title, desc, facts, link = slip
    c = THEMES[theme]
    w, strip, top, lh, rows = 500, 30, 14, 26, 9
    h = top * 2 + rows * lh
    xl, xr = strip + 22, w - strip - 22
    out = [f'<mask id="h"><rect width="{w}" height="{h}" fill="#fff"/>']
    for i in range(20):
        cy = 13 + i * 26
        if cy > h - 8:
            break
        out.append(f'<circle cx="15" cy="{cy}" r="5" fill="#000"/><circle cx="{w - 15}" cy="{cy}" r="5" fill="#000"/>')
    out.append("</mask>")
    out.append(f'<g mask="url(#h)"><rect width="{w}" height="{h}" rx="3" fill="{c["paper"]}"/>')
    for r in (1, 7):
        out.append(f'<rect x="{strip}" y="{top + r * lh}" width="{w - 2 * strip}" height="{min(3, rows - r) * lh}" fill="{c["band"]}"/>')
    out.append("</g>")
    for x in (strip, w - strip):
        out.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="{c["perf"]}" stroke-dasharray="2 5"/>')

    def y(row):
        return top + row * lh + 18

    def t(x, row, s, anchor="start", weight=None, size=None, fill=None):
        a = f' text-anchor="{anchor}"' if anchor != "start" else ""
        wt = f' font-weight="{weight}"' if weight else ""
        z = f' font-size="{size}"' if size else ""
        f = f' fill="{fill}"' if fill else ""
        return f'<text x="{x}" y="{y(row)}"{a}{wt}{z}{f}>{escape(s)}</text>'

    out.append(f'<g font-family="{MONO}" font-size="15" fill="{c["ink"]}">')
    out.append(t(xl, 0, f"NO. {no}", size=13, fill=c["faint"]) + t(xr, 0, kind, anchor="end", size=13, fill=c["faint"]))
    out.append(t(xl, 1, title, weight=700, size=21))
    out.append(t(xl, 2, desc[0]) + t(xl, 3, desc[1]))
    yr = top + 4 * lh + 13
    out.append(f'<line x1="{xl}" y1="{yr}" x2="{xr}" y2="{yr}" stroke="{c["ink"]}" stroke-width="1.3" stroke-dasharray="7 3"/>')
    for i, (label, val) in enumerate(facts):
        out.append(t(xl, 5 + i, label) + t(xr, 5 + i, val, anchor="end", weight=700))
    out.append(t(xl, 8, "OPEN", size=13, fill=c["faint"]) + t(xl + 48, 8, link, weight=700))
    out.append("</g>")
    alt = f"{title.title()}: {' '.join(desc).capitalize()} " + ", ".join(f"{l.lower()} {v}" for l, v in facts) + "."
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{escape(alt)}">{"".join(out)}</svg>')


if __name__ == "__main__":
    here = Path(__file__).parent
    (here / "slips").mkdir(exist_ok=True)
    for name in THEMES:
        (here / f"journal-{name}.svg").write_text(build(name), encoding="utf-8")
        for slip in SLIPS:
            (here / "slips" / f"{slip[0]}-{name}.svg").write_text(build_slip(name, slip), encoding="utf-8")
    print("wrote journal + slips")
