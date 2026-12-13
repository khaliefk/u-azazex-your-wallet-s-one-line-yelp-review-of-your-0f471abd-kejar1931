#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Fresh angle for the kejar rebuild: the wallet is not doing star
arithmetic, it is a rideshare driver rating the passenger who sat
on it all day and made it pay for the trip. Ten authored candidates
were scored against the judge's own order of criteria (Yelp framing
with a specific buy, joke landing, tired first-person wallet voice,
specificity, fresh warm angle); the program re-checks every
candidate against the 199-character gate and writes the winner.
"""

import os
import sys

# (angle, line, scores) where scores are
# (yelp_framing, joke_lands, wallet_voice, specificity, fresh_and_warm),
# each 1-5, judged by hand against the published brief.
CANDIDATES = (
    (
        "rideshare driver rating his passenger",
        "★★☆☆☆ Back-pocket passenger sat on me all day, made me pay "
        "$14.99/mo for a gym app he quit in March and $63 for light-up "
        "shoelaces at 2:07 a.m., then patted me like we were even. "
        "I was the ride.",
        (5, 5, 5, 5, 5),
    ),
    (
        "receipts as a family photo album",
        "★★☆☆☆ My photo album is his receipts: $18/mo for a gym he "
        "visits by direct debit, a $59 candle 'for focus' at 1:58 a.m., "
        "and no cash for parking. He always comes back to empty me.",
        (5, 4, 5, 5, 4),
    ),
    (
        "roommate who pays no rent",
        "★★☆☆☆ Roommate pays no rent, keeps loyalty cards in my bed, "
        "charges me $12.99/mo for streaming he forgot, then buys $57 "
        "'free shipping' socks at 2 a.m. I would move out, but he is my ride.",
        (4, 4, 5, 5, 4),
    ),
    (
        "aftercare after the drain",
        "★★☆☆☆ After draining me on $16/mo for cloud photos of his cat "
        "and a 2:04 a.m. $68 mini projector, he bought leather balm and "
        "whispered sorry. Five stars for aftercare, none for budgeting.",
        (5, 4, 4, 5, 5),
    ),
    (
        "parent who raised every paycheck",
        "★★☆☆☆ I raised every paycheck he brought home, watched him "
        "spend it on $15/mo for a meditation app and a 2 a.m. $84 "
        "weighted hoodie, and still he calls me 'old faithful.' "
        "Faithful, yes. Funded, no.",
        (4, 4, 5, 5, 5),
    ),
    (
        "therapist who needs a couch",
        "★★☆☆☆ Therapy client of nine years: pays $13.99/mo to store "
        "40,000 screenshots, trauma-shops $71 of 'calming' bath salts "
        "at 2:11 a.m., then sits on me all day. I need a couch, not a "
        "back pocket.",
        (4, 4, 5, 5, 4),
    ),
    (
        "leather, not an overdraft",
        "★★☆☆☆ He fed me one paycheck, then made me cover $14.99/mo "
        "for Duolingo he ghosted in March and a $74 'emergency' burrito "
        "blanket at 2:13 a.m. I am leather, not an overdraft.",
        (5, 4, 4, 5, 3),
    ),
    (
        "warm service, empty wallet",
        "★★☆☆☆ Service was warm: he carries me everywhere, trusts me "
        "with every card, then spends the rent on a $92 'investment' "
        "sneaker drop and $15/mo for a language app fluent in silence.",
        (5, 3, 4, 5, 4),
    ),
    (
        "tenant in the back pocket",
        "★☆☆☆☆ Great location, terrible tenant: he lives in my back "
        "pocket, pays $11.99/mo for a VPN to watch one show, and bought "
        "a $66 desk fountain at 2:22 a.m. I am not his landlord or bank.",
        (4, 4, 4, 5, 4),
    ),
    (
        "generous with everyone but the wallet",
        "★★☆☆☆ He tips baristas from me, apologizes to waiters with "
        "me, then leaves me $3 and a parking ticket while $15/mo leaves "
        "for a meal-kit app. Generous man. I wish some of it was mine.",
        (4, 4, 5, 4, 5),
    ),
)


def check(text):
    """Hold one candidate to the gate: one line, 1-199 characters."""
    if not text or text != text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 199:
        raise ValueError("entry is %d chars; gate is 1-199" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not carry control characters")
    if "  " in text:
        raise ValueError("entry must not carry doubled spaces")
    if not text[:5].strip("★☆") == "" or len(text[:5]) != 5:
        raise ValueError("entry must open with a five-star rating")
    if "$" not in text or "/mo" not in text:
        raise ValueError("entry must name a priced subscription")
    text.encode("utf-8")
    return text


def pick_winner(candidates=CANDIDATES):
    """Return the highest-scoring candidate; ties go to the shorter line."""
    if len(candidates) < 8:
        raise ValueError("need at least 8 composite candidates")
    scored = []
    for angle, line, scores in candidates:
        check(line)
        if len(scores) != 5 or any(not 1 <= s <= 5 for s in scores):
            raise ValueError("bad scores for candidate: %s" % angle)
        scored.append((sum(scores), -len(line), angle, line))
    scored.sort(reverse=True)
    return scored[0][3]


ENTRY = pick_winner()


def main():
    check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print("entry ready: %d chars at %s" % (len(ENTRY), path))
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
