"""Write one short DIY home recipe inspired by Baccarat Rouge 540's public notes.

Deterministic, offline, standard library only. Several candidate recipes are
kept as data; each is rendered, checked (volumes add up, every public note is
covered, length fits, no safety-guarantee wording) and scored, and the
strongest is written to /output/entry.txt.
"""
import os
import re
import sys

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")
MAX_CHARS = 1000

# Public notes of the scent and the words that show a recipe covers each one.
PUBLIC_NOTES = {
    "saffron": ("saffron",),
    "jasmine": ("jasmine",),
    "amberwood": ("amberwood",),
    "ambergris": ("ambergris",),
    "fir balsam": ("fir balsam",),
    "cedar": ("cedar",),
    "sugar cane": ("sugar cane",),
    "ambroxan": ("ambroxan",),
    "oakmoss": ("oakmoss",),
}

# Words that would promise safety; the brief forbids guaranteeing it.
BANNED = re.compile(r"\b(safe|safely|safety|harmless|non-?toxic|hypoallergenic|guarantee\w*|risk-free)\b", re.I)

CANDIDATES = [
    {
        "name": "A: 10 mL bottle, all materials at 10%",
        "total_ml": 10.0,
        "lines": [
            # (millilitres, material, note it carries)
            # base: fir balsam, cedar, sugar cane, oakmoss
            (1.2, "cedarwood Virginia", "cedar"),
            (0.4, "fir balsam absolute", "fir balsam"),
            (0.8, "ethyl maltol", "burnt sugar cane"),
            (0.1, "Evernyl", "oakmoss"),
            # heart: amberwood, ambergris (Ambroxan)
            (3.0, "Ambroxan", "ambergris"),
            (2.0, "Iso E Super", "amberwood"),
            # top: saffron, jasmine
            (1.8, "Hedione", "jasmine"),
            (0.2, "jasmine absolute", "jasmine"),
            (0.5, "Safraleine", "saffron"),
        ],
    },
    {
        "name": "B: 30 mL, neat materials in drops",
        "total_ml": None,
        "lines": [
            (40, "Ambroxan", "ambergris"),
            (30, "Iso E Super", "amberwood"),
            (12, "cedarwood", "cedar"),
            (6, "fir balsam", "fir balsam"),
            (4, "Evernyl", "oakmoss"),
            (20, "Hedione", "jasmine"),
            (6, "ethyl maltol 10%", "sugar cane"),
            (4, "Safraleine", "saffron"),
        ],
    },
    {
        "name": "C: minimal four-material sketch",
        "total_ml": None,
        "lines": [
            (5, "Ambroxan", "ambergris"),
            (3, "Hedione", "jasmine"),
            (1, "ethyl maltol", "sugar cane"),
            (1, "Safraleine", "saffron"),
        ],
    },
]


def render(c):
    if c["total_ml"] is not None:
        lines = c["lines"]

        def row(ml, mat, note):
            # Skip the note when the material's name already says it.
            return f"{ml:.1f} {mat}" if note in mat else f"{ml:.1f} {mat} ({note})"

        base = "\n".join(row(*ln) for ln in lines[:4])
        heart = "\n".join(row(*ln) for ln in lines[4:6])
        top = "\n".join(row(*ln) for ln in lines[6:])
        return (
            "Rouge Ember: an original home blend from Baccarat Rouge 540's public notes.\n"
            "Buy each from a perfumery-supply shop at 10% in perfumer's alcohol, or dilute it: "
            "1 g in 9 g alcohol (warm Ambroxan and ethyl maltol in a water bath until clear).\n"
            "Pipette, in mL, base first, into a 10 mL amber spray bottle:\n"
            f"Base\n{base}\nHeart\n{heart}\nTop\n{top}\n"
            f"= {c['total_ml']:.1f} mL at about 10% aromatics, ready to wear.\n"
            "Safraleine plus ethyl maltol make the burnt-sugar saffron glow, Ambroxan plus Iso E "
            "the airy woods; keep Safraleine low or it turns medicinal.\n"
            "Cap, shake, date. Macerate 4 weeks cool and dark, shaking weekly; it has settled when "
            "a blotter shows no raw alcohol. Cloudy? Chill, then coffee-filter.\n"
            "Wear: patch-test first, then 2-3 sprays to neck and clothes. Store capped, cool, "
            "dark; use within a year."
        )
    body = "\n".join(f"{n} drops {mat} ({note})" for n, mat, note in c["lines"])
    return (
        "Home blend inspired by Baccarat Rouge 540.\n"
        f"{body}\n"
        "Add 25 mL perfumer's alcohol. Rest 4 weeks, then wear 2-3 sprays."
    )


def check(c, text):
    """Return (score, problems). Higher score is a stronger recipe."""
    problems = []
    low = text.lower()
    if not text.strip() or len(text) > MAX_CHARS:
        problems.append(f"length {len(text)}")
    if BANNED.search(text):
        problems.append("safety-guarantee wording")
    if c["total_ml"] is not None:
        added = round(sum(q for q, _, _ in c["lines"]), 2)
        if added != c["total_ml"]:
            problems.append(f"volumes add to {added}, not {c['total_ml']}")
    covered = sum(any(w in low for w in words) for words in PUBLIC_NOTES.values())
    steps = sum(k in low for k in ("dilut", "macerat", "settled", "store", "spray", "patch"))
    score = covered * 3 + steps * 2 + (5 if c["total_ml"] is not None else 0)
    if problems:
        score = -1
    return score, problems


def main():
    results = []
    for c in CANDIDATES:
        text = render(c)
        score, problems = check(c, text)
        results.append((score, c["name"], text, problems))
        print(f"[{score:>3}] {c['name']} ({len(text)} chars) {problems or ''}", file=sys.stderr)
    best = max(results, key=lambda r: r[0])  # first wins a tie: deterministic
    if best[0] < 0:
        sys.exit("no candidate passed its checks")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as f:
        f.write(best[2])
    print(f"chose {best[1]}", file=sys.stderr)


if __name__ == "__main__":
    main()
