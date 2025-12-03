from itertools import combinations


with open("input.txt", "r") as f:
    banks = []
    for line in f:
        line = line.strip()
        banks.append(int(line))


sum = 0
for bank in banks:
    max = float('-inf')
    for j in combinations(str(bank), 2):
        num = int(''.join(j))
        if num > max:
            max = num

    sum += max


print(sum)