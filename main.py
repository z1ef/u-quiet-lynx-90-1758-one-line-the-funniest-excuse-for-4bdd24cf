"""Write one funny excuse for being late to work to /output/entry.txt."""

ENTRY = (
    "My alarm worked fine, but my toddler turned my work shoes into "
    "doll boats and sailed my car keys down the hallway."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Deterministic: the same single line on every run.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
