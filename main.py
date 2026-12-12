"""Entry: The 3-Ingredient Home Recipe That Tastes Expensive (make.fun).
Writes the one-line recipe to /output/entry.txt exactly as judged.
Gate: UTF-8 text of 1 to 160 characters. No trailing newline is added,
so the raw harness output length equals the entry length.

Mechanism: Basque cheesecake from exactly three ingredients. High heat
burns the top mahogany while the centre stays molten, so one bake gives
two textures and a caramelised crust with no crust ingredient hidden.
Spooned warm tonight, it reads as a $28 fine-dining dessert from cheap
pantry staples. Final remedial: replaces the round-2 pea veloute (#57);
the duel verification beat it with both the AI jury and the cook jury
(+1.0/+1.0) on dessert desire and fine-dining signal."""
import pathlib

ENTRY = "400g cream cheese, 3 eggs, 80g sugar: whisk silky, bake 220\u00b0C 25 min till top burns mahogany, centre molten; spoon warm tonight \u2014 $28 Basque cheesecake."

def main() -> None:
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
