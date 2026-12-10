#!/run/current-system/sw/bin/python3

#Seed: smqnhbjc
#Password start: 1531
#Password length: 16

seed = "smqnhbjc"
password_start = 1531
password_length = 16
seeded_phrase = seed
current_step = 1

while len(seeded_phrase) < password_start+password_length:
    seeded_phrase += seeded_phrase[current_step-1:current_step*2-1][::-1]
    current_step+=1
print(seeded_phrase[password_start-1:password_start+password_length-1])
