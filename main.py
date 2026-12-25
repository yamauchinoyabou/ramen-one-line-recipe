"""Prints the one-line ramen recipe contest entry."""

from pathlib import Path

RECIPE_LINE = (
    "Simmer kombu and shiitake 10 minutes in 500 ml water, pour over"
    " 2 tbsp white miso, add noodles boiled 2 minutes, top with scallions"
    " and a 6-minute egg, then flame a Valencia orange peel."
)


def write_entry(line: str) -> None:
    payload = f"{line}\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(RECIPE_LINE)
    write_entry(RECIPE_LINE)


if __name__ == "__main__":
    main()
