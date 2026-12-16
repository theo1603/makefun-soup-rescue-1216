"""Write a rescue plan for an oversalted pot of vegetable soup."""

import os

PLAN = """1. Put kettle on. Ladle 1 litre broth into jar; chill as salty stock to dilute later. (2 minutes)
2. Add 750 ml hot water, 300 g frozen mixed vegetables, 75 g red lentils, 1 tablespoon tomato paste, 1 teaspoon dried herbs and black pepper.
3. Simmer 12 minutes, stirring twice, until lentils melt in.
4. Taste; stir in 2 teaspoons lemon juice or vinegar, a pinch of sugar and 1 tablespoon olive oil.
5. Still too salty? Jar 500 ml soup, add 500 ml hot water, simmer 3 minutes. Serve with plain bread.
Why it works: only removing salty liquid and adding unsalted bulk lowers salt; acid and oil soften what remains.
"""


def main() -> None:
    words = len(PLAN.split())
    chars = len(PLAN)
    assert words <= 120, f"plan is {words} words, over the 120-word limit"
    assert chars <= 780, f"plan is {chars} characters, over the 780-character gate"

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"wrote {path}: {words} words, {chars} characters")


if __name__ == "__main__":
    main()
