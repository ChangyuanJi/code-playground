"""Draw a Sierpinski triangle in the terminal."""

import argparse


def triangle(depth: int) -> list[str]:
    """Build a triangle by stacking three copies of the previous level."""
    if depth < 0:
        raise ValueError("depth must be non-negative")

    rows = ["*"]
    for _ in range(depth):
        padding = " " * len(rows)
        top = [padding + row + padding for row in rows]
        bottom = [row + " " + row for row in rows]
        rows = top + bottom

    return [row.rstrip() for row in rows]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "depth", nargs="?", type=int, choices=range(8), default=3,
        help="number of iterations (default: 3)",
    )
    args = parser.parse_args()
    print("\n".join(triangle(args.depth)))


if __name__ == "__main__":
    main()
