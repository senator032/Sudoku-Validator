# 9x9 Sudoku board representation (0 represents empty cells)
board = [
    [0, 0, 0, 2, 6, 0, 7, 0, 1],
    [6, 8, 0, 0, 7, 0, 0, 9, 0],
    [1, 9, 0, 0, 0, 4, 5, 0, 0],
    [8, 2, 0, 1, 0, 0, 0, 4, 0],
    [0, 0, 4, 6, 0, 2, 9, 0, 0],
    [0, 5, 0, 0, 0, 3, 0, 2, 8],
    [0, 0, 9, 3, 0, 0, 0, 7, 4],
    [0, 4, 0, 0, 5, 0, 0, 3, 6],
    [7, 0, 3, 0, 1, 8, 0, 0, 0]
]

def sudoku_validator() -> bool:
    # Validate rows and columns for Sudoku rules
    row = set()
    col = set()

    for i in range(9):
        for j in range(9):
            # Check row duplicates
            if board[i][j] != 0:
                if board[i][j] not in row:
                    row.add(board[i][j])
                else:
                    print(f'Duplicate {board[i][j]} in row {i + 1}')
                    return False

            # Check column duplicates
            if board[j][i] != 0:
                if board[j][i] not in col:
                    col.add(board[j][i])
                else:
                    print(f'Duplicate {board[j][i]} in col {i + 1}')
                    return False

        # Reset sets for next row/column iteration
        row.clear()
        col.clear()

    # Validate 3x3 boxes for Sudoku rules
    box = set()

    # Iterate through each 3x3 box in the grid
    for x in range(0, 9, 3):
        for y in range(0, 9, 3):
            for i in range(x, x + 3):
                for j in range(y, y + 3):
                    # Skip empty cells
                    if board[i][j] == 0:
                        continue

                    # Check for duplicates in the 3x3 box
                    if board[i][j] not in box:
                        box.add(board[i][j])
                    else:
                        print(f'Duplicate {board[i][j]} in box {x * 3 + y + 1}')
                        return False
            # Reset set for next box iteration
            box.clear()

    return True



if __name__ == '__main__':
    # Run the validator and display result
    if sudoku_validator():
        print('Sudoku valid')