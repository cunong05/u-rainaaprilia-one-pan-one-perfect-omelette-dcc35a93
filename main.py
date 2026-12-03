"""One Pan, One Perfect Omelette — make.fun entry writer.

Writes the single complete omelette recipe to /output/entry.txt and prints it.
Gate: UTF-8 text, 1-1000 characters, not only whitespace.
"""

import os


ENTRY = """One-Pan Perfect Omelette (serves 1)

You need: 3 large eggs, 1 tbsp butter, 2 tbsp milk, 1/4 tsp salt, a pinch of pepper, 30g grated cheddar, 2 tbsp diced ham, 1 tbsp chives.

1. Whisk eggs, milk, salt and pepper 20 seconds, just until blended.
2. Melt butter in a 20cm pan over medium heat, 1 minute, until foaming.
3. Pour in eggs. Stir gently 30 seconds, then stop.
4. Cook 1 minute more on medium-low until edges set and the top stays glossy.
5. Scatter cheese and ham on one half, fold the other over, rest 30 seconds.
6. Slide onto a warm plate, add chives, serve at once.

Variations: (1) Mushroom & thyme: swap ham for 40g sauteed mushrooms plus thyme. (2) Smoky tomato: swap cheddar for 30g smoked mozzarella, add 2 tbsp diced tomato.

Tips: (1) Don't beat eggs to froth - just blended stays tender. (2) Take the pan off the heat while the top is glossy; carry-over heat finishes it. (3) Medium-low heat, about 3 minutes total, keeps it golden, never brown or rubbery."""


def validate_entry(text):
    """Gate: UTF-8 text, 1-1000 chars, not only whitespace."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    text.encode("utf-8")
    return text


def main():
    entry = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    print(f"[{len(entry)} chars]")


if __name__ == "__main__":
    main()
