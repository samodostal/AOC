import re


valve_map = {}


class Valve:
    def __init__(self, name, flow, valves):
        self.name = name
        self.flow = flow
        self.valves = valves

    def print(self):
        print(self.name, self.flow, self.valves)


def main():
    answer1 = None
    answer2 = None

    file = open("./16.txt")
    data = file.read()
    words = data.split()
    lines = list(filter(None, data.split("\n")))
    chunks = list(filter(None, data.split("\n\n")))
    lines_nums = [list(map(int, re.findall(r"-?\d+", l))) for l in lines]

    for line in lines:
        valve_name = line[6:8]
        flow = list(map(int, re.findall(r"-?\d+", line)))[0]

        valves = line.split("to ")[1].split(" ")
        valves.pop(0)
        valves = "".join(valves).split(",")

        valve = Valve(valve_name, flow, valves)
        valve_map[valve_name] = valve

    print(valve_map["AA"].print())

    print("Answer 1: ", answer1)
    print("Answer 2: ", answer2)


if __name__ == "__main__":
    main()
