import re
import copy

rocks = [
    [[0, 0], [1, 0], [2, 0], [3, 0]],
    [[1, 0], [1, 1], [1, 2], [0, 1], [2, 1]],
    [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]],
    [[0, 0], [0, 1], [0, 2], [0, 3]],
    [[0, 0], [1, 0], [0, 1], [1, 1]],
]


def tallest_y(tiles):
    if not tiles:
        return 0

    tallest = tiles[0]
    for tile in tiles:
        if tile[1] > tallest[1]:
            tallest = tile
    return tallest[1] + 1


def is_valid(rock, fallen_tiles):
    for tile in rock:
        if tile[1] < 0 or tile in fallen_tiles:
            return False
    return True


def move_with_jet(rock, jet, fallen_tiles):
    initial = copy.deepcopy(rock)
    for tile in rock:
        tile[0] += jet
        if tile[0] < 0 or tile[0] > 6 or tile in fallen_tiles:
            return initial
    return rock


def main():
    answer1 = None
    answer2 = None

    file = open("./17.txt")
    data = file.read()
    jet = [
        (1 if ch == ">" else -1)
        for ch in list(filter(None, data.split("\n")))[0]
    ]

    rock_index = 0
    jet_index = 0
    fallen_tiles = []

    for i in range(1000):
        rock = copy.deepcopy(rocks[rock_index])

        tallest_tile_y = tallest_y(fallen_tiles)
        for j in range(len(rock)):
            rock[j][0] += 2
            rock[j][1] += tallest_tile_y + 3

        stage = "jet"  # 'jet' | 'fall'

        falling_rock = copy.deepcopy(rock)
        previous_falling_rock = copy.deepcopy(falling_rock)

        while True:
            previous_falling_rock = copy.deepcopy(falling_rock)
            if stage == "jet":
                jet_value = jet[jet_index]
                jet_index = (jet_index + 1) % len(jet)

                falling_rock = move_with_jet(
                    copy.deepcopy(falling_rock), jet_value, fallen_tiles
                )
            else:
                for j in range(len(falling_rock)):
                    falling_rock[j][1] -= 1

                if not is_valid(falling_rock, fallen_tiles):
                    break

            stage = "fall" if stage == "jet" else "jet"

        print(i + 1)
        for tile in previous_falling_rock:
            fallen_tiles.append(copy.deepcopy(tile))
            # fallen_tiles = fallen_tiles[-200:]

        rock_index = (rock_index + 1) % len(rocks)

    print(fallen_tiles)

    lines = []

    for y in range(1000, -1, -1):
        lines.append("")
        for x in range(7, -1, -1):
            if [x, y] in fallen_tiles:
                lines[-1] += "X"
            else:
                lines[-1] += "_"
        lines[-1] += "\n"

    print(lines)
    # write lines to file test.txt
    with open("test.txt", "w") as f:
        f.writelines(lines)
    return

    bottom_coords = {
        (x, y) for [x, y] in fallen_tiles if y >= 1000 and y <= 1005
    }

    print(bottom_coords)

    for i in range(1005, tallest_y(fallen_tiles) + 3):
        coords = {
            (x, y - i) for [x, y] in fallen_tiles if y >= i and y <= i + 5
        }
        print(coords)

        if bottom_coords == coords:
            print("Found pattern!", i)
            return

    # print(tallest_y(fallen_tiles))

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
