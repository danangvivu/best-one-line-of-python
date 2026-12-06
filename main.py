"""Best One Line of Python — entry program.

Writes the single-line Python entry to /output/entry.txt (or $ENTRY_OUT).
The entry itself is one line of Python: a Monte Carlo proof of the
Monty Hall problem — switching doors wins 2 times in 3.

Mechanism: the car is behind a random door, the player picks a random
door; switching wins exactly when the first pick was not the car, so
`randrange(3) != randrange(3)` is True with probability 2/3. 99,999
trials make the printed share land within ~0.2 points of 66.7%.
"""

import os

ENTRY = 'import random;print(f"Monty Hall: switching doors wins {sum(random.randrange(3)!=random.randrange(3)for _ in range(99999))/99999:.1%} of the time")'


def main():
    assert 1 <= len(ENTRY) <= 500, f"entry is {len(ENTRY)} chars, gate needs 1-500"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
