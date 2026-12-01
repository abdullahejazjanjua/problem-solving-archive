from tracemalloc import start


tachyon_manifold = []

with open("input.txt", "r") as f:
    for line in f:
        line = line.strip()
        tachyon_manifold.append([point for point in line])


x, y = [(x, y) for x, row in enumerate(tachyon_manifold) for y, column in enumerate(row) if column == 'S'][0]


beam_split_count = 0

for i in range(len(tachyon_manifold)):
    if i == 0:
        continue



    row = tachyon_manifold[x - i]
    splitter_locations = []
    for j, col in enumerate(row):
        if col == '^':
            splitter_locations.append((x - i, j - 1))

    splitter_locations.sort(key=lambda x: x[1])


