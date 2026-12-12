"""Entry: The 3-Ingredient Home Recipe That Tastes Expensive (make.fun).
Writes the one-line recipe to /output/entry.txt exactly as judged.
Gate: UTF-8 text of 1 to 160 characters. No trailing newline is added,
so the raw harness output length equals the entry length.

Mechanism: brown butter (milk solids toasted nutty) plus peas blitzed
half to a silk puree and half left whole gives two textures from one
ingredient; parmesan snowed over the top seasons and reads fine dining.
Three cheap ingredients, five minutes, no fourth ingredient hidden.
Round 2 remedial: replaces the round-1 lemon posset (#977), whose
three-hour chill lost to hot eat-tonight dishes."""
import pathlib

ENTRY = "300g frozen peas, 50g butter, 30g parmesan: brown butter 2 min, peas 3 min bright; blitz half to silk, fold rest whole, snow parmesan — $28 velouté tonight."

def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
