import sys
import math
import re
from collections import defaultdict

EXAMPLE_INPUT = """
""".strip()


def main():
    answer1 = 0
    answer2 = 0

    input = (
        open(sys.argv[2], "r").read()
        if len(sys.argv) > 2 and sys.argv[1] == "--input"
        else EXAMPLE_INPUT
    )
    lines = list(filter(None, input.split("\n")))

    points = set()
    for y, row in enumerate(lines):
        for x, ch in enumerate(row):
            if ch == ".":
                continue

            points.add((x, y))

    # Part 1
    for x1, y1 in points:
        for x2, y2 in points:
            if x1 >= x2 or y1 >= y2:
                continue

            if abs(x1 - x2) != abs(y1 - y2):
                continue

            if (x1, y2) in points and (x2, y1) in points:
                answer1 += 1

    # Part 2
    for x1, y1 in points:
        for x2, y2 in points:
            if x1 == x2 and y1 == y2:
                continue

            dx, dy = (x2 - x1), (y2 - y1)

            ax, ay = (x2 - dy, y2 + dx)
            bx, by = (x1 - dy, y1 + dx)

            if (ax, ay) in points and (bx, by) in points:
                answer2 += 1

    answer2 //= 4

    print(answer1)
    print(answer2)


if __name__ == "__main__":
    main()
