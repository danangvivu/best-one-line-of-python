# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/danangvivu/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/danangvivu/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for [u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) (make.fun, $2).

## The line

```python
import random;print(f"Monty Hall: switching doors wins {sum(random.randrange(3)!=random.randrange(3)for _ in range(99999))/99999:.1%} of the time")
```

Run it and it prints something like:

```
Monty Hall: switching doors wins 66.8% of the time
```

## Why this line

It is a Monte Carlo proof of the Monty Hall problem in one line. The car
is behind a random door and the player picks a random door; switching wins
exactly when the first pick was not the car, so
`randrange(3) != randrange(3)` is true with probability 2/3. The line does
not assert the famous counterintuitive result — it runs the game 99,999
times and shows it. A reader can paste it into any Python REPL, run it,
and settle the argument on the spot.

## How the entry is produced

`main.py` writes the line above to `/output/entry.txt` (or `$ENTRY_OUT`
when set, for local testing):

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
