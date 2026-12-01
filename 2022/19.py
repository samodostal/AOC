import re

ore = 0
clay = 1
obsidian = 2
geode = 3

max_geodes = 0


def try_buy_robot(stone, robots, stones, limits, recipes):
    if robots[stone] >= limits[stone]:
        return

    for recipe in recipes[stone]:
        needed_amount, needed_stone = recipe
        if stones[needed_stone] < needed_amount:
            return

    robots[stone] += 1

    for recipe in recipes[stone]:
        amount, st = recipe
        stones[st] -= amount


def dfs(robots, stones, limits, recipes, time):
    global max_geodes
    print(robots, stones, limits, recipes, time)

    if time == 0:
        max_geodes = max(max_geodes, stones[3])
        return stones[3]

    highest = 0
    for stone in [geode, obsidian, clay, ore]:
        try_buy_robot(stone, robots, stones, limits, recipes)

        for i, robot in enumerate(robots):
            stones[i] += robot

        h = dfs(robots.copy(), stones.copy(), limits, recipes, time - 1)
        highest = max(highest, h)

    return highest


def main():
    answer1 = None
    answer2 = None

    file = open("./19.txt")
    data = file.read()
    lines = list(filter(None, data.split("\n")))
    lines_nums = [list(map(int, re.findall(r"-?\d+", l))) for l in lines]

    for line in lines_nums:
        assert len(line) == 7
        id = line[0]

        limits = {}
        limits[ore] = max(line[1], line[2], line[3], line[5])
        limits[clay] = line[4]
        limits[obsidian] = line[6]
        limits[geode] = 99999

        recipes = [
            [(line[1], ore)],
            [(line[2], ore)],
            [(line[3], ore), (line[4], clay)],
            [(line[5], ore), (line[6], obsidian)],
        ]

        dfs([1, 0, 0, 0], [0, 0, 0, 0], limits, recipes, 24)

    answer1 = max_geodes

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
