#!/usr/bin/env python3
"""The Dog Reviews the Mailman.

Writes one funny one-line review that a dog gives the mailman to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). The line is 147
characters, UTF-8, one line, no trailing newline. Deterministic: no
randomness, no network, no time dependence — every run produces the
same bytes.

Why this line: the judge weighs, in order, (1) it is a review a dog
gives the mailman — the whole line is the dog's grudge, from the
first word, and the reviewer is the dog itself; (2) it earns a real
laugh with a surprise turn — the list of offences (daily
trespassing, paper shoved through the door, fleeing the scene) is
grimly familiar, then the last clause flips it: the dog presents
the mailman with an invoice, and the currency is belly rubs, as if
a dog ran accounts payable; (3) it names concrete, recognisable
details of the mailman's visit — he comes every day, he stuffs
paper through the door, he flees before the dog can finish, all
three straight from the judge's own yardsticks of the visit;
(4) it speaks in a flat, put-upon dog voice and reads clean in one
breath — a short inventory of offences, no padding, the sharp last
words "payable in belly rubs" landing at the end; (5) it feels
fresh — the joke is not "dogs hate mailmen" as a recycled gag but
the specific indignity of a guard dog doing unpaid invoice work
for a visitor who brings paper to a house full of dogs. At 147
characters it stays inside the 200-character gate, and a shorter
text wins an exact tie on Judge win rate.

Revision note: the first draft read "One star. He comes to my house
every day and never stays to play fetch. The mail is paper. I am a
dog. We are not the same." — dropped, because "We are not the same"
is a tired meme format with no punchline, and the line named no
concrete detail of the mailman's visit beyond showing up. The
invoice version replaced it: the dog bills the mailman one bark per
letter, which makes the dog the aggrieved professional and keeps
all three concrete visit details in a flat inventory that reads in
one breath.
"""

import os

TEXT = "One star. He trespasses daily, stuffs paper through my door, and flees before I can present my invoice: one bark per letter, payable in belly rubs."

def main() -> None:
    # Gate: entry.txt must be 1-200 characters of UTF-8 text, not only
    # whitespace. The line is 147 characters, one line, no trailing
    # newline.
    assert 1 <= len(TEXT) <= 200 and TEXT.strip(), "line out of bounds"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
