#!/usr/bin/env python3
"""One-line excuse, in the cat's own voice, for knocking it over.

Candidates drafted for this entry (original, cat-voiced):
  1. Legalistic: "Your Honour, the mug occupied my sunbeam without a
     permit; I merely enforced the 3 p.m. nap ordinance, and gravity
     handled the eviction."
  2. Incident-report: "I filed the vase under 'act of paw': it blocked
     my patrol route, ignored three warning taps, and gravity signed
     the incident report."
  3. Promotion: "Technically I didn't knock your glasses off - I
     promoted them from 'in my way on the counter' to 'floor decor,'
     effective immediately."

Candidate 1 wins: a concrete object (the mug), a concrete prize (the
3 p.m. sunbeam), a fresh courtroom angle instead of the stock
gravity-testing line, and a twist at the end - the cat only served
notice; gravity did the dirty work. It sounds like a cat who is not
sorry at all.

Revision pass: "occupied" became "was squatting" (funnier, more
catlike contempt), the sunbeam got its 3 p.m. timestamp up front, and
"enforced the ordinance" became "served the eviction notice" so the
final clause - gravity carried it out - lands as the punchline.
"""

import os

LINE = (
    "Your Honour, the mug was squatting in my 3 p.m. sunbeam without "
    "a permit — I just served the eviction notice; gravity carried "
    "it out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
