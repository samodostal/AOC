with open('./set.txt') as file:
    lines = file.read().splitlines()
    for line in lines:
        print(line)
