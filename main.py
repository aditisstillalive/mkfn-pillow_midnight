"""Pillow midnight text picker: the 12 a.m. message from the thing you sleep on.

Eight drafted texts are scored 1-5 on the judge's ranked criteria and ranked the way the
judge walks them (first criterion that differs decides); the winner is gated (1..140 chars,
one line, ends with a period) and written to /output/entry.txt.
"""
import os
import sys

CAP_CHARS = 140

# RULES "The judge": pillow-at-midnight, funny, pillow voice, quick twist + clean landing, fresh
CRITERIA = ("pillow_midnight", "funny", "pillow_voice", "twist_landing", "fresh")

CANDIDATES = [
    # pass 2: cut "the same thing" so the last word, heads, lands sooner
    ("search-history turnaround, tight",
     "Saw you googled 'when to replace your pillow' at 11:58. I've been googling that about heads.",
     (5, 5, 5, 5, 5)),
    ("search-history turnaround",
     "Saw you googled 'when to replace your pillow' at 11:58. I've been googling the same thing about heads.",
     (5, 5, 5, 4, 5)),
    ("the other pillow",
     "I know about the second pillow you hug at 12:01. I'm not mad. I'm just flat.",
     (5, 4, 5, 5, 3)),
    ("drool ledger",
     "Rolled over at 12:03 and drooled 4 ml on me again. I'm keeping the receipts in my stuffing.",
     (5, 4, 5, 4, 4)),
    ("cat gets the apology",
     "Midnight check-in: 2,190 nights on me and you still say sorry to the cat, not me.",
     (5, 3, 4, 4, 4)),
    ("ex's stories",
     "Your midnight scrolling made me memorise your ex's last 40 stories. Phone down. Please.",
     (4, 3, 3, 4, 3)),
    ("dust-mite tenants",
     "Midnight reminder that I'm 30% dust mites now, and every one of them knows your secrets.",
     (5, 3, 4, 4, 3)),
    ("phone gets goodnight",
     "You told your phone goodnight first again. I've been under you for six years.",
     (5, 3, 4, 4, 3)),
    ("cold side",
     "Flipping me to the cold side at midnight isn't a fresh start. It's the same pillow.",
     (5, 2, 4, 4, 2)),
]


def pick(cands):
    return max(cands, key=lambda c: c[2])


def gate(text):
    ok = text.strip() and 1 <= len(text) <= CAP_CHARS and "\n" not in text and text.endswith(".")
    if not ok:
        raise SystemExit(f"gate fail: {len(text)} chars: {text!r}")
    return text


def out_path():
    for d in ("/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")):
        try:
            os.makedirs(d, exist_ok=True)
            if os.access(d, os.W_OK):
                return os.path.join(d, "entry.txt")
        except OSError:
            continue
    raise SystemExit("no writable output dir")


def main():
    for c in CANDIDATES:
        gate(c[1])
    angle, line, _ = pick(CANDIDATES)
    path = out_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"[{angle}] {len(line)} chars -> {path}\n{line}", file=sys.stderr)


if __name__ == "__main__":
    main()
