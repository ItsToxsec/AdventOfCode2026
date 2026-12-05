num_array = {}

with open("./Day1.txt", "r") as file:
    for line in file:
        currNum = line.strip()
        if currNum not in num_array:
            num_array.update({currNum: 1})
        else:
            num_array[currNum] = num_array.get(currNum, 0) + 1
top_3 = sorted(num_array.items(), key=lambda x: x[1], reverse=True)[:3]
total_mult_top = 1
for num, val in top_3:
    total_mult_top = total_mult_top * int(num)
print(total_mult_top)
# finalNum = 485695285

bot_3 = sorted(num_array.items(), key=lambda x: x[1])[:3]
total_mult_bot = 1
for num, val in bot_3:
    total_mult_bot = total_mult_bot * int(num)
print(total_mult_bot)
# finalNum = 104035328
