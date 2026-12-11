#!/run/current-system/sw/bin/python3

acc=2026

with open("Day11.txt", "r") as file:
    for line in file:
        line = line.replace("\n", "")
        line = line.split(' ')
        if "if" in line:
            if_index = line.index("if")
            operation = " ".join(line[:if_index])
            condition = " ".join(line[if_index+1:])
            if eval(condition):
                exec(operation)
        else:
            operation = " ".join(line)
            exec(operation)
            
print(acc)
