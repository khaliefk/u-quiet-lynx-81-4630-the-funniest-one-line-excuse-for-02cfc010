"""The Funniest One-Line Excuse for Being Late: write one excuse line.

The program holds a shortlist of candidate excuses, checks every one
against the gate (a single line of 1 to 120 characters, with something
on the line besides spaces), and writes the chosen line to
/output/entry.txt. When /output cannot be written, it falls back to
./entry.txt in the current folder. Standard library only, no network,
no randomness: every run writes the same bytes.

The chosen line runs on hubris. The speaker arrives early, treats the
early arrival as a win worth celebrating with coffee, and the coffee
stop turns the win into a late arrival. The last two words carry the
punch: the cup in hand belongs to Kevin, so the detour cost time and
identity at once. The excuse admits fault, names a concrete delay of
20 minutes, and ends on the surprising detail.
"""

from pathlib import Path

CANDIDATES = [
    "I was early, stopped for coffee to celebrate, and arrived late with a cup that says Kevin.",
    "I was ready, keys in hand, then sat down 'for one minute' in a chair that knows me.",
    "I left early, went back for my keys, then my phone, then the courage to walk in late.",
    "A toddler pressed every elevator button, then looked at me like I'd done it.",
    "My neighbor chose my doorway to explain his divorce, his boat, and why the HOA fears him.",
    "I sneezed with toothpaste in my mouth and had to restart being a person.",
    "I spilled coffee on my shirt, changed, then spilled coffee on the shirt I'd changed into.",
    "I waved at a stranger who wasn't waving at me, so I hid in a bakery for 15 minutes.",
    "I rehearsed being on time in the mirror and the rehearsal ran 20 minutes long.",
    "The elevator stopped on every floor for people who pressed both buttons and believed in nothing.",
    "I got stuck behind a man paying for gum with exact change and a story about 1987.",
    "My phone updated at 8:59, restarted twice, and woke up thinking it was still yesterday.",
    "My umbrella flipped inside out, so I arrived as a man being attacked by his own weather.",
    "My keys were in the coat I swore I'd never wear again, which I found by wearing it.",
    "I took a shortcut through the park and got adopted by a lost dog with a better sense of direction.",
    "I was early until the barista called 'Kevin' and I waited to see if Kevin was me.",
    "I put my shoes on the wrong feet, fixed them, then did it again with more confidence.",
    "I got held up by strangers who needed one more group photo, 'but funnier this time.'",
    "My cat sat on my shoes at 8:04 and, legally, became my manager until 8:20.",
    "I left on time, but my card needed a PIN my brain had filed under 'later.'",
    "I was early, celebrated with coffee, and arrived 20 minutes late holding Kevin's cup.",
]

FINAL = CANDIDATES[-1]


def check(text):
    """Raise ValueError unless text is one non-blank line of 1-120 chars."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.strip() == "":
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    return text


def write_entry(text):
    """Write text to /output/entry.txt, falling back to ./entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(text, encoding="utf-8")
        return fallback


def main():
    for candidate in CANDIDATES:
        check(candidate)
    check(FINAL)
    if FINAL not in CANDIDATES:
        raise ValueError("FINAL must come from CANDIDATES")
    path = write_entry(FINAL)
    print(FINAL)
    print(f"characters: {len(FINAL)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
