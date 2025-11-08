# main.py

from sudoku_input import get_sudoku_grid
from solver import solve_sudoku, print_board

def main():
    print("=== Sudoku Solver ===\n")
    sudoku = get_sudoku_grid()

    print("Input Puzzle:")
    print_board(sudoku)

    if solve_sudoku(sudoku):
        print("\nSolved Sudoku:")
        print_board(sudoku)
    else:
        print("\nNo solution exists for the given puzzle!")

if __name__ == "__main__":
    main()
