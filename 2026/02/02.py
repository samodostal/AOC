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

    o = ["r", "o", "y", "g", "b", "v"]

    m = {}
    for ch in lines[0]:
        if not m.get(ch, None):
            m[ch] = 0
        m[ch] += 1

    # Part 1
    p = 0
    for ch in lines[0]:
        i = o.index(ch)

        answer1 += (i - p - 1) % len(o) + 1
        p = i

    # Part 2
    p = 0
    while m:
        hc, hd = "r", 0
        for ch in m.keys():
            i = o.index(ch)
            dist = (i - p - 1) % len(o) + 1
            if dist > hd:
                hd = dist
                hc = ch

        answer2 += hd

        m[hc] -= 1
        if m[hc] == 0:
            m.pop(hc)

        p = o.index(hc)

    print(answer1)
    print(answer2)


if __name__ == "__main__":
    main()
