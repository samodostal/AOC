digits = ["=", "-", "0", "1", "2"]


def to_decimal(number):
    base = 5
    base_index = 0

    decimal = 0

    for i in range(len(number) - 1, -1, -1):
        digit = number[i]
        decimal += (digits.index(digit) - 2) * (base**base_index)
        base_index += 1

    return decimal


def decimal_to(decimal):
    base = 5
    number_str = ""

    while decimal > 0:
        match decimal % base:
            case 4:
                number_str += "-"
                decimal += 1
            case 3:
                number_str += "="
                decimal += 2
            case x:
                number_str += str(x)
        decimal //= base

    return number_str[::-1]


def main():
    answer1 = None
    answer2 = None

    file = open("./25.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))

    sum = 0

    for line in lines:
        sum += to_decimal(line)

    answer1 = decimal_to(sum)

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
