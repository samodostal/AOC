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
    lines = list(map(int, filter(None, input.split("\n"))))

    l = []
    m = {}

    # Part 1 and 2
    for line in lines:
        if m.get(line, None) is None:
            l.append(line)
            m[line] = 0

        m[line] += 1

    s = sorted(l, key=lambda x: m[x], reverse=True)

    answer1 = math.prod(s[0:3])
    answer2 = math.prod(s[-3:])

    print(answer1)
    print(answer2)


if __name__ == "__main__":
    main()
