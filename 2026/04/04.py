import sys
import math
import re
from collections import defaultdict

EXAMPLE_INPUT = """
""".strip()


def try_len(line, l):
    for i in range(l):
        s = set(line[i::l]) - {"?"}
        if len(s) > 1:
            return False

    return True


def main():
    answer1 = 0
    answer2 = 0

    input = (
        open(sys.argv[2], "r").read()
        if len(sys.argv) > 2 and sys.argv[1] == "--input"
        else EXAMPLE_INPUT
    )
    lines = list(filter(None, input.split("\n")))

    # Part 1
    for line in lines:
        x = 0
        for l in range(1, len(line)):
            if try_len(line, l):
                x = l
                break

        if x == 0:
            x = len(line)

        answer1 += x

    # Part 2
    line = "".join(lines)
    for l in range(1, len(line)):
        if try_len(line, l):
            answer2 = l
            break

    print(answer1)
    print(answer2)


if __name__ == "__main__":
    main()
