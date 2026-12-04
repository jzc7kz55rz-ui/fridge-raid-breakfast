import os

ENTRY = """The 8-Minute Pantry Power Omelette

Ingredients (1 serving):
- 2 eggs
- 1/2 cup rolled oats
- 1/4 cup Greek yogurt
- 1/2 cup frozen spinach or peas
- 1 slice cheese, torn
- 1 tsp oil or butter, salt, pepper, pinch of chilli flakes

Steps:
1. Heat the oil in a pan on medium; toss in the frozen veg and cook 2 minutes until thawed and sizzling.
2. Whisk the eggs with the yogurt, salt and pepper; stir in the oats and rest 1 minute.
3. Pour the egg mix over the veg, scatter the cheese, cover with a lid and cook 3 minutes until just set.
4. Slide onto a plate, add chilli flakes, eat straight from the pan if you are late.

Protein: about 26 g per serving. Time: 8 minutes, one pan, no washing-up queue."""
MAX_CHARS = 1000  # the gate accepts 1..1000 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
