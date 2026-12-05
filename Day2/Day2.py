robot_path = "roygbv"
count = 0
letter_count = 0
last_location = 0

with open("./Day2.txt", "r") as file:
    for line in file:
        for letter in line:
            location = robot_path.index(letter)
            if count == 0:
                if location == 0:
                    count += 6
                    last_location = location
                else:
                    count += location
                    last_location = location
            else:
                if last_location >= location:
                    curr_val = location + 6 - last_location
                    count += curr_val
                    # print(count)
                    last_location = location
                else:
                    curr_val = location - last_location
                    count += curr_val
                    print("")
                    last_location = location

print(count)
