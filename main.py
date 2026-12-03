import os

TEXT = (
    "Miso-Butter Corn Cheese Toast: Spread one thick slice of bread with "
    "butter mashed with a teaspoon of white miso, edge to edge. Scatter "
    "over it a handful of sweet corn kernels and a handful of grated "
    "mozzarella. Toast until the cheese bubbles and the edges turn crisp "
    "and golden. The miso melts into the butter, the corn pops with "
    "sweetness, and every bite is salty, creamy and crunchy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
