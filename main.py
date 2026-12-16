import os

# Kitchen Candle, inspired-by mahogany, home formula.
#
# Design notes, from the fragrance-candle skill:
# - A kitchen candle must clear cooking smells, not
#   fight them, so warm wood leads and a clean green
#   herbal lift keeps the room smelling fresh.
# - Eight percent fragrance load in soy wax is the
#   sweet spot: strong throw, no sweating, safe burn.
# - Temperatures matter: melt hot, add fragrance at
#   sixty degrees, pour cooler, or the scent burns off.
# - Cure before judging: a week or two lets the woods
#   settle, and the first burn tells the truth after.
# - Safety is part of the recipe: trimmed wick, four
#   hours maximum, never unattended, away from drafts.
# - Inspired-by only: an original home blend in the
#   mahogany family, not the original formula.

TEXT = """Inspired-by mahogany candle for the kitchen; not the original formula.
Batch: 184 g soy wax + 16 g fragrance oil (8% load) = 200 g candle, cotton wick sized for a 75 mm jar.
Scent split: mahogany/teakwood 7 g, cedarwood 4 g, oakmoss-style accord 2 g, lavender 2 g, geranium 1 g. Warm wood first, clean green-herbal lift so it clears cooking smells instead of fighting them.
1. Melt wax to 75 C in a double boiler; remove from heat.
2. At 60 C stir in fragrance slowly for 2 minutes (below its flash point; never exceed the supplier/IFRA limit).
3. Pour at 55 C into a warmed jar, centre the wick, cool undisturbed.
4. Cure 7-14 days before the first burn.
Safety: trim wick to 5 mm, burn max 4 hours, never leave unattended, keep from drafts, curtains, children and pets."""


# Revision: warm woods after dinner, never sweet.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


main()
