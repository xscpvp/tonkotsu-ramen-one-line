"""One-line rich tonkotsu ramen recipe entry.

Writes the recipe as UTF-8 text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). The recipe is a single English
sentence of at most 200 characters: pressure-cooked pork-bone broth
emulsified with back fat until milky, soy-mirin tare, 90-second noodles,
chashu, ajitama, scallions, nori, and black garlic oil.
"""

import os

RECIPE = (
    "Pressure-cook pork bones 90 minutes, blend back fat until milky, "
    "season with soy-mirin tare, pour over noodles boiled 90 seconds, "
    "and top with chashu, ajitama, scallions, nori and black garlic oil."
)


def main() -> None:
    # Guard the contest gate: one line, 1-200 characters, not only space.
    if not 1 <= len(RECIPE) <= 200 or "\n" in RECIPE or not RECIPE.strip():
        raise ValueError("recipe must be one line of 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
