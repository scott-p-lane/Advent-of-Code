# Need to read input.txt which contains a two-dimensional matrix. Each line is a row, and each character of each line is a column.
with open('input_for_problem.txt', 'r') as f:
    matrix = [list(line.strip()) for line in f] 

row_count = len(matrix)
col_count = len(matrix[0]) if row_count > 0 else 0
square_count = 0

# For each row in the matrix, check each cell for '#' character. If found, then do the following:
# - Look find the index of all other '#' characters in the same row (after the current cell)
# - For each of those indices, calculate the distance between the current cell and the other '#' cell.
# - For each of the distances, check the cells at (current_row_index + distance, current_col_index) and (current_row_index + distance, current_col_index + distance) for '#' character.
for row_index, row in enumerate(matrix):
    for col_index, cell in enumerate(row):
        if cell == '#':
            other_hash_indices = [i for i in range(col_index + 1, len(row)) if row[i] == '#']
            for other_index in other_hash_indices:
                distance = other_index - col_index
                if row_index + distance < row_count and matrix[row_index + distance][col_index] == '#':
                    print(f"Found '#' at ({row_index + distance}, {col_index})")
                    if col_index + distance < col_count and matrix[row_index + distance][col_index + distance] == '#':
                        print(f"Found '#' at ({row_index + distance}, {col_index + distance})")
                        square_count += 1

print(f"Total squares found: {square_count}")

