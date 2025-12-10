from functools import total_ordering
from itertools import zip_longest
from posixpath import curdir


notations = []

with open("input.txt", "r") as f:
    for line in f:
        notations.append(line)


notations = [list(row) for row in zip_longest(*notations, fillvalue=' ')]
# for n in notations:
#     print(n)

# exit()
total_val = 0
current_i = 0
op = " "

for notation in notations:
    operator = notation[-1]
    vals = notation[:-1]
    vals = [v for v in vals if v.strip()]

    if not vals:
        if current_i != 0:
            total_val += current_i
            current_i = 0

        continue

    val_str = ''.join(vals)
    val_int = int(val_str)

    if not operator.isspace():
        op = operator

    print(f"val: {val_int} op: {op}")
    if current_i == 0:
            current_i = val_int
    else:
        if op == "*":
            current_i *= val_int
        elif op == "+":
            current_i += val_int


print(total_val)