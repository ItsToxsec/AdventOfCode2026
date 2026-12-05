letter_array = {"r": 0, "v": 0, "b": 0, "g": 0, "y": 0, "o": 0}

with open("./Pt2.txt", "r") as file:
    for line in file:
        for letter in line:
            letter_array[letter] = letter_array.get(letter, 0) + 1
print(letter_array)
count = 0
curr_location = 0
last_location = 0
for letter, value in letter_array.items():
    print(letter, value)
    curr_location = key_order.index(letter)
    if value == 0:
        pass
    else:
        print("current location " + str(curr_location))
        print(
            "added value: "
            + str((6 - (curr_location - last_location)) + (value - 1) * 6)
        )
        count += (6 - (curr_location - last_location)) + (value - 1) * 6
        print("last location: " + str(last_location))
        last_location = curr_location
        print("running count " + str(count))
print(count)
