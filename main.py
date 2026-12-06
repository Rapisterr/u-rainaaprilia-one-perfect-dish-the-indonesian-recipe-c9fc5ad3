#!/usr/bin/env python3
"""One Perfect Dish: Rendang Sapi Minangkabau.

Writes the recipe text to /output/entry.txt (UTF-8, 920 characters).
Stdlib only; the program writes to /output/entry.txt and nowhere else.
"""

RECIPE = """RENDANG SAPI — serves 4. Beef chuck 500g, cut into 4cm cubes. Thick coconut milk 400ml, thin coconut milk 200ml. Spice paste: 8 shallots, 5 garlic cloves, 3 red chillies, 2cm ginger, 2cm galangal, 1 tsp turmeric. Whole spices: 2 lemongrass stalks bruised, 3 kaffir lime leaves, 1 turmeric leaf, 2 bay leaves, 1 cinnamon stick, 3 cloves, 1 star anise. 1 tbsp tamarind water, 1 tsp palm sugar, salt.
Blend the paste smooth. Simmer the thick milk in a wok over medium heat 10 minutes until the oil splits. Add the paste and whole spices; fry 5 minutes until fragrant. Add the beef, stir to coat, then pour in the thin milk. Simmer on low for 2.5–3 hours, stirring every 15 minutes, until the sauce thickens and darkens to a deep brown and the beef yields to a fork. Add tamarind and sugar in the last 30 minutes; season.
The kitchen fills with toasted coconut and lemongrass; each cube is dark, glossy and meltingly tender."""


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
