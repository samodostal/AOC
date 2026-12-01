import re


def main():
    answer1 = None
    answer2 = None

    file = open("./21.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))

    while "root" not in locals():
        for line in lines:
            var, op = line.split(": ")
            try:
                locals()[var] = eval(op)
            except NameError:
                pass

    print(locals()['root'])

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
