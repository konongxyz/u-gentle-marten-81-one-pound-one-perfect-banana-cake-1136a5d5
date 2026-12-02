# One Pound, One Perfect Banana Cake — @konongsz
# Brown-butter creaming + caramelised-banana pound cake, written from scratch.
# The program writes the recipe text to /output/entry.txt (gate: 1-1000 chars).
# Output contract: one recipe text, 1-1000 chars, UTF-8, deterministic.
import os

# One named technique: brown the butter first, then cream it — the toffee note
# is the cake's signature; the banana is mashed into the creamed base, never
# just stirred in at the end.
TEXT = (
    "Brown-Butter Banana Pound Cake\n"
    "1 lb (454 g) plain flour; 1 lb (454 g) unsalted butter; 1 lb (454 g) caster sugar; "
    "1 lb (454 g) eggs, about 8 large; 1 lb (454 g) very ripe bananas, about 3, black-spotted.\n"
    "\n"
    "1. Brown half the butter 4 min till nutty and amber; cool 10 min. Cream the rest with sugar 5 min till pale. Beat in the eggs one by one, then the mashed banana.\n"
    "2. Fold flour in 2 goes, 30 sec each; stop once it disappears. Pour into a greased, lined 9x5 in loaf tin.\n"
    "3. Bake 175C (350F) 55-65 min till deep gold and toffee-scented; a skewer comes out with moist crumbs. Cool in the tin 15 min, then rack it.\n"
    "\n"
    "Variations: Walnut-Choc: fold in 100 g walnuts + 80 g dark chocolate. Espresso-Spice: 1 tbsp instant coffee + 1 tsp cinnamon in the flour.\n"
    "\n"
    "Tips: 1. Bananas must be black-spotted - pale ones give no flavour. 2. Brown the butter, never melt it plain - it carries the toffee note. 3. Stop the moment flour disappears - overmixing makes a tough, flat crumb."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
