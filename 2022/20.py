import re


def mix(tuples_arr, arr_len):
    for index in range(arr_len):
        tuple_to_move = [(i, x) for i, x in tuples_arr if i == index][0]
        tuple_to_move_index = tuples_arr.index(tuple_to_move)

        if tuple_to_move[1] == 0:
            continue

        tuples_arr.remove(tuple_to_move)

        insert_index = (tuple_to_move_index + tuple_to_move[1]) % (
            arr_len - 1
        )

        if insert_index == 0:  # wtf???
            tuples_arr.append(tuple_to_move)
        else:
            tuples_arr.insert(
                (tuple_to_move_index + tuple_to_move[1]) % (arr_len - 1),
                tuple_to_move,
            )


def main():
    answer1 = None
    answer2 = None

    file = open("./20.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))

    decryption_key = 811589153
    tuples_arr = []

    for line in lines:
        num = int(line)
        tuples_arr.append(num * decryption_key)

    tuples_arr = [(i, x) for i, x in enumerate(tuples_arr)]
    arr_len = len(tuples_arr)


    for _ in range(10):
        mix(tuples_arr, arr_len)

    parsed_arr = [val for _, val in tuples_arr]
    val_zero_index = parsed_arr.index(0)

    coords = set()
    offsets = {1000, 2000, 3000}

    for offset in offsets:
        coord = parsed_arr[(val_zero_index + offset) % arr_len]
        coords.add(coord)

    answer1 = sum(coords)

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
