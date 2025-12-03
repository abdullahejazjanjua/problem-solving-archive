with open("input.txt", "r") as f:
    banks = []
    for line in f:
        line = line.strip()
        banks.append(int(line))

def get_max_sequence(num):
    max_num = ""
    k = 11
    while True:

        if k == 0:
            if len(num) > 0:
                max_num += max(num)
            break

        k_nums = num[:-k]
        max_digit = max(k_nums)
        idx = k_nums.index(max_digit)
        max_num += max_digit
        num = num[idx + 1:]
        k -= 1

    return int(max_num)

sum = 0
for bank in banks:
    max_combination = get_max_sequence(str(bank))
    print(max_combination)
    sum += max_combination

print(sum)