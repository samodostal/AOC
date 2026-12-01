import collections

record = {"^": [0, -1], ">": [1, 0], "v": [0, 1], "<": [-1, 0]}
DIR_ADDERS = [[0, 1], [1, 0], [-1, 0], [0, -1]]


def get_neighbors(current_pos, special_tiles, cols, rows):
    special_tiles_pos = [(x, y) for _, [x, y] in special_tiles]
    x, y = current_pos
    neighbors = []
    for dir in DIR_ADDERS:
        new_pos = (x + dir[0], y + dir[1])
        if (
            new_pos[0] >= 0
            and new_pos[0] < cols
            and new_pos[1] >= 0
            and new_pos[1] < rows
            and new_pos not in special_tiles_pos
        ):
            neighbors.append(new_pos)

    return neighbors


def next(tiles, cols, rows):
    next_tiles = []

    for tile in tiles:
        char, pos = tile
        adders = record[char]
        next_pos = [
            (pos[0] + adders[0]) % rows,
            (pos[1] + adders[1]) % cols,
        ]
        next_tiles.append((char, next_pos))

    return next_tiles


def main():
    answer1 = None
    answer2 = None

    file = open("./24.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))

    special_tiles = []

    for y in range(1, len(lines) - 1):
        for x in range(1, len(lines[y]) - 1):
            tile = lines[y][x]
            if tile != "." and tile != "#":
                special_tiles.append((tile, [x - 1, y - 1]))

    cols = len(lines[0]) - 2
    rows = len(lines) - 2
    print(special_tiles, cols, rows)

    start = (0, (0, -1))

    tiles_in_time = {0: special_tiles}
    queue = collections.deque([start])
    used = set(start)

    while queue:
        tile = queue.popleft()
        print(tile)
        time, pos = tile
        if tiles_in_time.get(time + 1) is None:
            tiles_in_time[time + 1] = next(tiles_in_time[time], cols, rows)

        neighbors = [
            (time + 1, neighbor)
            for neighbor in get_neighbors(
                pos, tiles_in_time[time + 1], cols, rows
            )
        ]
        neighbors.append((time + 1, pos))

        for neighbor in neighbors:
            if neighbor in used:
                continue

            used.add(neighbor)
            queue.append(neighbor)

            if neighbor[1][0] == 119 and neighbor[1][1] == 25:
                print("found!", neighbor)
                exit()

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
