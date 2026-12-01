import re


def main():
    answer1 = None
    answer2 = None

    file = open("./4.txt")
    data = file.read()
    words = data.split()
    lines = list(filter(None, data.split("\n")))
    chunks = list(filter(None, data.split("\n\n")))
    lines_nums = [list(map(int, re.findall(r"\d+", l))) for l in lines]



    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()

# nums = list(map(int, re.findall(r"\d+", l)))
