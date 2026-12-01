from aocd import data, submit, lines, numbers
from math import *

answer1 = None
answer2 = None

###########################################


def main():
    global answer1, answer2

    line = [int(n) for n in lines[0].split(",")]
    # line = [int(n) for n in "1,9,10,3,2,3,11,0,99,30,40,50".split(",")]

    for noun in range(100):
        for verb in range(100):
            line2 = line.copy()
            index = 0
            line2[1] = noun
            line2[2] = verb
            while True:
                op = int(line2[index])
                if op == 99:
                    break

                id1 = line2[index + 1]
                id2 = line2[index + 2]
                id3 = line2[index + 3]

                if op == 1:
                    line2[id3] = line2[id1] + line2[id2]
                elif op == 2:
                    line2[id3] = line2[id1] * line2[id2]

                index += 4

            if line2[0] == 19690720:
                answer2 = 100 * noun + verb
                return


###########################################


def submit_answers():
    if answer1 is not None:
        print("Submitting answer1: ", answer1)
        submit(answer1, part="a", day=2, year=2019)
    if answer2 is not None:
        print("Submitting answer1: ", answer1)
        submit(answer2, part="b", day=2, year=2019)


if __name__ == "__main__":
    main()
    submit_answers()
