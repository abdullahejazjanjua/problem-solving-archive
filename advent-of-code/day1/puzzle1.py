def is_valid(num):

    total_digits = len(num)
    count = 0
    for i in range(1, total_digits):
        result = [num[j:j+i] for j in range(0, total_digits, i)]
        valid = all(i == j for i in result for j in result)
        if valid:
            count = len(result)

    return (count >= 2)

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
        if is_valid(str(i)):
            sum += i

print(sum)