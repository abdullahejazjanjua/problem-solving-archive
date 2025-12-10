notations = []

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        notations.append(line.split())

notations = [list(row) for row in zip(*notations)]

total_val = 0
for notation in notations:
    operator = notation[-1]
    vals = notation[:-1]
    current_val = int(vals[0])
    vals = vals[1:]

    for val in vals:
        if operator == "*":
            current_val *= int(val)
        elif operator == "+":
            current_val += int(val)

    total_val += current_val

print(total_val)
