#!/run/current-system/sw/bin/python3
import math

seed = "smqnhbjc"
password_start = 100000000001531
password_length = 16
password = ""
def find_step(position):
    return math.ceil(
        (math.sqrt(1 + 8 * (position - len(seed))) - 1) / 2
    )
def string_length_fun(step):
    return len(seed) + step * (step + 1) // 2
def previous_position(position, step):
    return string_length_fun(step) + step - position

for position in range(password_start, password_start + password_length):

    while position > len(seed):

        # Calculate the step that generated this position
        current_step = find_step(position)

        # Calculate the string length at that step
        string_length = string_length_fun(current_step)

        # Calculate the previous position
        position = previous_position(position, current_step)

    password += seed[position - 1]

print(password)
