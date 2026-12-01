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
for row_idx, row in enumerate(board):
    for col_idx, col in enumerate(row):
        count = adjacent_rolls(row_idx, col_idx)
        if (adjacent_rolls(row_idx, col_idx) < 4):
            num_rolls += 1


print(num_rolls)
