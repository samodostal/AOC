import re
import collections

mods = [
    (1, 0, 0),
    (-1, 0, 0),
    (0, 1, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 0, -1),
]


def reaches_outside(cube, cubes):
    queue = collections.deque([cube])
    used = set(cube)

    LENGTH = 5000

    while queue and len(used) < LENGTH:
        current_cube = queue.popleft()
        x, y, z = current_cube
        for mod in mods:
            x1, y1, z1 = mod
            neighbor = (x + x1, y + y1, z + z1)
            if neighbor not in cubes and neighbor not in used:
                queue.append(neighbor)
                used.add(neighbor)

    if len(used) >= LENGTH:
        return True
    return False


def main():
    answer1 = None
    answer2 = None

    file = open("./18.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))
    lines_nums = [list(map(int, re.findall(r"-?\d+", l))) for l in lines]

    cubes = []
    count1 = 0
    count2 = 0

    for line in lines_nums:
        cube = ()
        for num in line:
            cube = cube + (num,)

        cubes.append(cube)

    i = 0

    for cube in cubes:
        i += 1
        print(i / len(cubes))
        x, y, z = cube
        for mod in mods:
            x1, y1, z1 = mod
            if (x + x1, y + y1, z + z1) not in cubes:
                count1 += 1
            if (x + x1, y + y1, z + z1) not in cubes and reaches_outside(
                (x + x1, y + y1, z + z1), cubes
            ):
                count2 += 1

    answer1 = count1
    answer2 = count2

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
