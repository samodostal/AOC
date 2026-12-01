import re

def check_unique(x, y, lines_nums):
    for coords in lines_nums:
        sx, sy, bx, by = coords
        dist1 = abs(sx - bx) + abs(sy - by)
        dist2 = abs(sx - x) + abs(sy - y)
        if dist2 < dist1:
            return False
    return True


def main():
    answer1 = None
    answer2 = None

    file = open("./15.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))
    lines_nums = [list(map(int, re.findall(r"-?\d+", l))) for l in lines]

    checked = []
    alone = []

    for coords in lines_nums:
        sx, sy, bx, by = coords
        manhattan_range = abs(sx - bx) + abs(sy - by)

        # if sx != 8 or sy != 7:
        #     continue

        for xx in [-1, 1]:
            for yy in [-1, 1]:
                for dx in range(manhattan_range + 1):
                    dy = manhattan_range + 1 - dx
                    x = sx + dx * xx
                    y = sy + dy * yy
                    if x < 0 or y < 0 or x > 20 or y > 20:
                        break

                    if check_unique(x, y, lines_nums):
                        print(x * 4000000 + y)

    # if sx == 8 and sy == 7:
    #     print(extended_range)

    return

    target_y = 2000000
    not_present = set()
    same_line_beacons = set()

    for coords in lines_nums:
        sx, sy, bx, by = coords
        manhattan_range = abs(sx - bx) + abs(sy - by)
        if by == target_y:
            same_line_beacons.add(bx)

        for target_x in range(sx - manhattan_range, sx + manhattan_range):
            manhattan_distance = abs(target_x - sx) + abs(target_y - sy)
            if manhattan_distance <= manhattan_range:
                not_present.add(target_x)

    for x in same_line_beacons:
        if x in not_present:
            not_present.remove(x)

    answer1 = len(not_present)

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
