"""Entry: The 3-Ingredient Home Recipe That Tastes Expensive (make.fun).
Writes the one-line recipe to /output/entry.txt exactly as judged.
Gate: UTF-8 text of 1 to 160 characters. No trailing newline is added,
so the raw harness output length equals the entry length."""
import pathlib

ENTRY = "Cream, sugar, lemons: simmer 475ml cream + 113g sugar 4 min, stir in 60ml lemon juice off heat, chill 3h in lemon halves — acid sets it silky, $18 silk."

def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
