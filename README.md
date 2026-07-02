# Sudoku Validator

A Python program that validates a partially filled Sudoku puzzle against standard Sudoku rules.

## Overview

This project implements a validator for 9x9 Sudoku puzzles. It checks if a given Sudoku board configuration complies with the fundamental rules of Sudoku:
- No duplicate numbers (1-9) in any row
- No duplicate numbers (1-9) in any column
- No duplicate numbers (1-9) in any 3x3 box

## How It Works

The validator checks all three constraint types:

1. **Row Validation**: Iterates through each row and ensures no duplicate numbers exist
2. **Column Validation**: Iterates through each column and ensures no duplicate numbers exist
3. **Box Validation**: Iterates through all nine 3x3 boxes and ensures no duplicate numbers exist

Empty cells (represented by `0`) are ignored during validation.

## Features

- ✅ Validates all Sudoku constraints (rows, columns, 3x3 boxes)
- ✅ Provides detailed error messages indicating where duplicates are found
- ✅ Efficient set-based duplicate detection
- ✅ Handles partially filled puzzles

## Usage

```bash
python main.py
```

The program will validate the hardcoded Sudoku board and output:
- `Sudoku valid` - if the board passes all validation rules
- Duplicate number warnings - if any violations are found

## Board Representation

The Sudoku board is represented as a 9x9 nested list where:
- `0` = Empty cell
- `1-9` = Placed number

Example:
```python
board = [
    [0, 0, 0, 2, 6, 0, 7, 0, 1],
    [6, 8, 0, 0, 7, 0, 0, 9, 0],
    ...
]
```

## Time Complexity

- **O(1)**: The validation always checks all 81 cells, making it constant time relative to board size
- Space: O(1) - Uses fixed-size sets to track numbers (max 9 elements each)

## Requirements

- Python 3.6+

## License

Open source project
