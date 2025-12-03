def is_valid(num):

    total_digits = len(num)
    if total_digits % 2 != 0:
        return True
    else:
       half = int(total_digits/2)
       return not (num[:half] == num[half:])

with open("input.txt", "r") as f:
    ranges = []
    for line in f:
        line = line.strip().replace(' ', '')

        for part in line.split(','):
            start, end = map(int, part.split('-'))
            ranges.append((start, end))

sum = 0
for start, end in ranges:
    for i in range(start, end + 1):
        if not is_valid(str(i)):
            sum += i

print(sum)