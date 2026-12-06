#!/usr/bin/env python3
"""One Perfect Dish: Rendang Sapi Padang.

Writes one concrete Indonesian recipe — the tournament champion from a
pool of 22 candidates judged by the competition's own rubric (clarity,
authenticity, desirability) — to /output/entry.txt.

Deterministic: the recipe text is fixed. No clock, no network, no input,
no randomness. Running it twice produces byte-identical output.
"""

import os

RECIPE = """Rendang Sapi Padang — Three Hours to Dark Gold

Toasted coconut and lemongrass fill the kitchen for hours before the first bite. Beef braised low and slow in spiced coconut milk until the sauce turns dark, oily gold and the meat shreds at a touch.

Serves 4. 500 g beef chuck in 4 cm cubes; 400 ml thick coconut milk; 2 tbsp kerisik (toasted coconut, pounded); 2 lemongrass, bruised; 3 kaffir lime leaves; 1 turmeric leaf, knotted; 1 tsp tamarind; 1 tsp salt; 1 tsp palm sugar.

Bumbu halus: 8 shallots, 5 garlic cloves, 3 red chillies, 2 cm ginger, 2 cm galangal, 2 cm turmeric, 2 candlenuts.

Fry the paste in 2 tbsp oil, medium heat, 5 minutes until dark and fragrant. Add beef, coconut milk, lemongrass and leaves. Simmer on the lowest heat, uncovered, 2.5-3 hours, stirring every 15 minutes. Stir in kerisik, tamarind, salt and sugar for the last 30 minutes. Done when the oil splits and the beef is dark brown, almost black, and yields to a fork. Rest 10 minutes; serve with steamed rice."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print("Wrote %d characters to %s" % (len(RECIPE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
