from pathlib import Path

TEXT = (
    "Miso-Butter Corn Cheese Toast: Spread one thick slice of bread with "
    "butter mashed with a teaspoon of white miso, edge to edge. Scatter "
    "over it a handful of sweet corn kernels and a handful of grated "
    "mozzarella. Toast until the cheese bubbles and the edges turn crisp "
    "and golden. The miso melts into the butter, the corn pops with "
    "sweetness, and every bite is salty, creamy and crunchy."
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
