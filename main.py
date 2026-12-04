"""make.fun entry: Fridge Raid Breakfast, the $5 student recipe.

Writes one original 10-minute, high-protein breakfast recipe to
/output/entry.txt.
"""

import os

RECIPE = """The One-Pan Dorm Scramble

Serves 1 · 10 minutes · ~28 g protein

You need:
- 2 eggs
- 1 slice of bread
- 2 tbsp rolled oats
- 3 tbsp Greek yogurt
- A handful of frozen peas
- 1 tsp butter or oil
- Salt, pepper and a pinch of chilli flakes

Steps:
1. Crack the eggs into a mug, add the oats, salt and pepper, and whisk until smooth.
2. Melt the butter in a pan over medium heat and fry the frozen peas for 1 minute.
3. Pour in the egg mix and scramble gently for 2 minutes, taking the pan off the heat just before it sets.
4. Toast the bread while the eggs rest.
5. Pile the scramble on the toast, dollop the yogurt on top, and finish with chilli flakes.

Protein: about 28 g per serving. Cost: roughly $1.20."""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe must be 1-1000 chars, got {len(text)}"
    assert "2 eggs" in text and "28 g protein" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back and confirm it is exactly what was intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    assert 1 <= len(back) <= 1000 and "2 eggs" in back and "28 g protein" in back
    print(f"verified /output/entry.txt: {len(back)} chars, read-back matches")


if __name__ == "__main__":
    main()
