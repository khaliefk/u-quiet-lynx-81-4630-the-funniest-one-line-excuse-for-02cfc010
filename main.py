"""The Funniest One-Line Excuse for Being Late: write one excuse line.

The program holds a shortlist of candidate excuses, scores every one
on four explicit axes (funny, human, original, dry-specific-surprising),
checks every one against the gate (a single line of 1 to 120
characters, with something on the line besides spaces), and writes the
highest-scoring line to /output/entry.txt. When /output cannot be
written, it falls back to ./entry.txt in the current folder. Standard
library only, no network, no randomness: every run writes the same
bytes.

Revision note: selection is no longer a fixed index. Each candidate
carries its own four-axis score below, the winner is the unique
maximum total, and the winning line is unchanged from the first
version. The chosen line runs on hubris. The speaker arrives early,
treats the early arrival as a win worth celebrating with coffee, and
the coffee stop turns the win into a late arrival. The last two words
carry the punch: the cup in hand belongs to Kevin, so the detour cost
time and identity at once. The excuse admits fault, names a concrete
delay of 20 minutes, and ends on the surprising detail.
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

# Explicit per-candidate scores, aligned by index with CANDIDATES.
# Each tuple is (funny, human, original, dry_specific_surprising),
# scored 0-10 by hand against the brief: a late excuse that reads like
# a real person, lands a dry specific detail, and ends on a surprise.
# The winner must be the unique maximum total; ties fail loudly below.
SCORES = [
    (8, 8, 7, 7),  # 00 early coffee, cup says Kevin: close, wordier ending
    (7, 8, 6, 5),  # 01 sat down for one minute: human, soft punch
    (7, 8, 6, 6),  # 02 keys, phone, courage: neat triple, familiar shape
    (7, 7, 6, 6),  # 03 toddler elevator buttons: vivid, blames a child
    (6, 7, 7, 6),  # 04 neighbor divorce and boat: specific, sprawls
    (7, 7, 7, 5),  # 05 toothpaste sneeze: gross-funny, thin surprise
    (6, 8, 5, 5),  # 06 coffee spill twice: relatable, predictable loop
    (7, 8, 7, 6),  # 07 hid in a bakery: charming, long detour
    (7, 7, 7, 6),  # 08 rehearsal ran long: clever, abstract delay
    (6, 6, 6, 5),  # 09 elevator both buttons: dry, generic crowd
    (6, 7, 6, 6),  # 10 exact change and 1987: specific, secondhand
    (6, 7, 5, 5),  # 11 phone update: common tech excuse
    (6, 7, 7, 5),  # 12 umbrella weather attack: image-led, no confession
    (6, 8, 6, 5),  # 13 coat found by wearing it: neat paradox, quiet
    (7, 7, 7, 6),  # 14 adopted by a dog: warm, excuse drifts cute
    (7, 7, 7, 7),  # 15 waited to see if Kevin was me: odd, passive
    (6, 8, 5, 5),  # 16 shoes twice with confidence: slapstick, worn
    (6, 7, 6, 5),  # 17 one more group photo: social, low stakes
    (8, 8, 7, 7),  # 18 cat as manager: strong, cat-excuse familiarity
    (6, 8, 6, 5),  # 19 PIN filed under later: human, small payoff
    (9, 9, 8, 9),  # 20 early, coffee, 20 minutes late, Kevin's cup: winner
]


def total_score(scores):
    """Return the summed four-axis score for one candidate."""
    return sum(scores)


def select_final():
    """Validate every candidate and score, return the unique winner.

    Raises ValueError when the score table is misaligned, a score is
    outside 0-10, a candidate fails the 1-120 single-line gate, or the
    top total is tied.
    """
    if len(SCORES) != len(CANDIDATES):
        raise ValueError("SCORES must align one-to-one with CANDIDATES")
    totals = []
    for candidate, scores in zip(CANDIDATES, SCORES):
        check(candidate)
        if len(scores) != 4:
            raise ValueError("each score tuple must hold four axes")
        for value in scores:
            if not isinstance(value, int) or not 0 <= value <= 10:
                raise ValueError("scores must be integers from 0 to 10")
        totals.append(total_score(scores))
    best = max(totals)
    if totals.count(best) != 1:
        raise ValueError("top score must be unique")
    return CANDIDATES[totals.index(best)]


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


FINAL = select_final()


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
    chosen = select_final()
    check(chosen)
    if chosen != FINAL:
        raise ValueError("selection must be deterministic")
    if chosen not in CANDIDATES:
        raise ValueError("FINAL must come from CANDIDATES")
    path = write_entry(chosen)
    print(FINAL)
    print(f"characters: {len(FINAL)}")
    print(f"written: {path}")


if __name__ == "__main__":
    main()
