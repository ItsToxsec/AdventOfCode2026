#!/run/current-system/sw/bin/python3
square_matrix = []
locations = []
line_num = 0

with open("./Day3.txt", "r") as file:
    for line in file:
        append_line = list(line.strip())
        for symbol, x in enumerate(append_line):
            if append_line[symbol] == "#":
                locations.append([line_num, symbol])
        line_num += 1
iterate_len = len(locations)
count = 0
for coords1 in range(iterate_len):
    x1, y1 = locations[coords1]
    for coords2 in range(coords1 + 1, iterate_len):
        x2, y2 = locations[coords2]
        dist = y2 - y1
        if x1 == x2:
            if [x2 + dist, y1] in locations and [x2 + dist, y2] in locations:
                count += 1
print(count)
