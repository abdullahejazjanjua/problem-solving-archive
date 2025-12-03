with open("rotations.txt", "r") as f:
    rotations = f.readlines()

current_digit = 50

count = 0

for rot in rotations:
    num_rotations = int(''.join(char for char in rot if char.isdigit()))
    direction = ''.join(char for char in rot if char.isalpha())
    prev_digit = current_digit

    if direction == 'L':
        for _ in range(num_rotations):
            current_digit = (current_digit - 1)
            if current_digit < 0:
                current_digit = current_digit + 100

            if current_digit == 0:
                count += 1

    else:
        for _ in range(num_rotations):
            current_digit = (current_digit + 1)
            if current_digit >= 100:
                current_digit = current_digit - 100

            if current_digit == 0:
                count += 1

print(count)