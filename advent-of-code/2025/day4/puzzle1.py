ranges = []

is_space = False
with open("input.txt", "r") as f:
    for line in f:
        if line.isspace():
            is_space = True
            continue

        if not is_space:
            start, end = line.split("-")
            ranges.append((int(start), int(end)))
        else:
            continue

ranges.sort(key=lambda x: x[0])

updated_ranges = [ranges[0]]
while ranges:
    start, end = updated_ranges[-1]
    other_start, other_end = ranges[0]

    if start <= other_end and other_start <= end:
        updated_ranges.pop()
        updated_ranges.append((min(start, other_start), max(end, other_end)))
    else:
        updated_ranges.append((other_start, other_end))

    ranges = ranges[1:]

total_fresh_ingredients = 0
for start, end in updated_ranges:
    total_fresh_ingredients += end - start + 1

print(total_fresh_ingredients)
