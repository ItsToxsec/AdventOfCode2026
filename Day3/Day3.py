square_matrix = []

with open("./Day3.txt", "r") as file:
    for line in file:
        append_line = line.strip()
        square_matrix.append(list(append_line))
