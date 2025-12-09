ranges = []
ingredients = []


is_space = False
with open("input.txt", "r") as f:
    for line in f:
        if line.isspace():
            is_space = True
            continue

        if not is_space:
            start, end = line.split('-')
            ranges.append((int(start), int(end)))
        else:
            ingredients.append(int(line))




valid_ingredients = 0


for ingredient in ingredients:
    for start, end in ranges:
        if start <= ingredient <= end:
            valid_ingredients += 1
            break


print(valid_ingredients)