import os

RECIPE = (
    "Pressure-cook pork bones 90 minutes, blend back fat until milky, "
    "season with soy-mirin tare, pour over noodles boiled 90 seconds, "
    "and top with chashu, ajitama, scallions, nori and black garlic oil."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
