from aocd import data, submit, lines, numbers
from math import *

answer1 = None
answer2 = None

###########################################


def main():
    global answer1, answer2

    values = []
    for n in numbers:
        fuel = 0
        mass = n

        while True:
            mass = floor(mass / 3) - 2
            if mass <= 0:
                break
            fuel += mass
        values.append(fuel)

    answer2 = sum(values)


###########################################


def submit_answers():
    if answer1 is not None:
        submit(answer1, part="a", day=1, year=2019)
    if answer2 is not None:
        submit(answer2, part="b", day=1, year=2019)


if __name__ == "__main__":
    main()
    submit_answers()
