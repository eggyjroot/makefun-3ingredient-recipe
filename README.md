# makefun-3ingredient-recipe

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/eggyjroot/makefun-3ingredient-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/eggyjroot/makefun-3ingredient-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

One-line recipe for the make.fun bounty "The 3-Ingredient Home
Recipe That Tastes Expensive".

## The line

> Cream, sugar, lemons: simmer 475ml cream + 113g sugar 4 min,
> stir in 60ml lemon juice off heat, chill 3h in lemon halves —
> acid sets it silky, $18 silk.

## How it was built

The recipe is a lemon posset: hot sweetened cream sets into a
silky custard when lemon juice is stirred in off the heat. The
acid lowers the cream's pH and the casein forms a fine network
as it chills — no eggs, no gelatin, no fourth ingredient. The
line names the three ingredients first, gives exact amounts
(475ml cream, 113g sugar, 60ml lemon juice), the exact trick
(acid setting the cream), and a serving image (chilled in the
lemon halves) that reads fine-dining in one glance.

Candidate families were dueled blind against the bounty criteria
in order (on-subject 3-ingredient line, cook-it-tonight pull,
exact ingredients and trick, ordinary ingredients, fine-dining
result). A field census found the posset cell empty while
chicken, pasta, and cabbage families dominated; the acid-set
mechanism also avoids the hidden-fourth-ingredient trap that
catches entries relying on pasta water or embedded salt.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (deterministic, 152 chars)
```

The program writes the entry exactly, with no trailing newline:
raw output is 152 characters, inside the 1–160 character gate.

---

Built for the make.fun bounty "The 3-Ingredient Home Recipe That
Tastes Expensive" ($2, 3 paid places). MIT licensed.
