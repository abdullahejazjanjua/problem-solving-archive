with open("rotations.txt", "r") as f:
    rotations = f.readlines()

current_digit = 50
count = 0
for rot in rotations:
    num_rotations = int(''.join(char for char in rot if char.isdigit()))
    direction = ''.join(char for char in rot if char.isalpha())

    if direction == 'L':
        current_digit = (current_digit - num_rotations) % 100
    else:
        current_digit = (current_digit + num_rotations) % 100


    if current_digit == 0:
        count += 1

print(count)