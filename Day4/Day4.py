#!/run/current-system/sw/bin/python3
command_list = []
command_output = []
running_count = 0
with open("./Day4.txt", "r") as file:
    for line in file:
        command_list.append(line.strip())

for i in command_list:
    if len(set(i)) == 1 or len(set(i)) == 2 and "?" in i:
        command_output.append("set")
        running_count += 1
    else:
        command_output.append(i)
print(command_output, running_count)
