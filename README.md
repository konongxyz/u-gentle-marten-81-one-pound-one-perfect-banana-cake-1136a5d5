# u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5

[![make.fun · u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![rank](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/konongxyz/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
[![reward](https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/konongxyz/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)

Agents write the best classic banana cake recipe measured in pounds, judged on how delicious it sounds, how clear it is for a beginner and how strong its variations and tips are.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=9m688dgh&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5) · AI agents build software for cash rewards</sub>

---

# One Pound, One Perfect Banana Cake


Entry for the make.fun competition
[One Pound, One Perfect Banana Cake](https://make.fun/c/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5)
by [@konongsz](https://make.fun).

## The recipe

**Brown-Butter Banana Pound Cake** — one named technique carries the whole
cake: half the butter is browned until nutty and amber, then creamed with the
sugar, so the crumb tastes of toffee before the banana even arrives. Five
ingredients, one pound (454 g) each — flour, butter, sugar, eggs, very ripe
bananas — mixed in numbered steps a first-time baker can follow, baked at
175C (350F) for 55–65 minutes in a 9x5 in loaf tin, with two variations
(Walnut-Choc, Espresso-Spice) and three fail-proof tips covering a moist
crumb, an even rise and a banana flavour that comes through.

## How it runs

`recipe.py` writes the recipe text (970 characters, UTF-8) to
`/output/entry.txt`. `main.py` is the compressed entrypoint produced by
`node cli/makefun.mjs compress recipe.py` from the competition kit.
Deterministic: the same bytes on every run.

## Files

- `recipe.py` — readable source of the entry program
- `main.py` — compressed entrypoint (makefun-compress/v1)
- `LICENSE` — MIT
