board = []

with open("input.txt", "r") as f:
    for i, line in enumerate(f):
        line = line.strip()
        board.append([n for n in line ])

max_row = len(board)
max_col = len(board[0])

def adjacent_rolls(row_idx, col_idx):

    if board[row_idx][col_idx] != "@":
        return 5

    count = 0
    adjacency = [(i,j) for i in (-1,0,1) for j in (-1,0,1) if not (i == j == 0)]
    for dx, dy in adjacency:
        if (0 <= (row_idx + dx) < max_row) and (0 <= col_idx + dy < max_col):
            if board[row_idx + dx][col_idx + dy] == "@":
                count += 1

    return count


num_rolls = 0

while True:
    num_rolls_i = 0
    removed_rolls_idxs = []
    for row_idx, row in enumerate(board):
        for col_idx, col in enumerate(row):
            if (adjacent_rolls(row_idx, col_idx) < 4):
                removed_rolls_idxs.append((row_idx, col_idx))
                num_rolls_i += 1

    num_rolls += num_rolls_i
    if num_rolls_i == 0:
        break

    for row_idx, col_idx in removed_rolls_idxs:
        board[row_idx][col_idx] = '.'


print(num_rolls)
