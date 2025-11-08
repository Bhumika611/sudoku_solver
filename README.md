# Sudoku Solver 🧩

## 🔍 Description
This Python program automatically solves any 9x9 Sudoku puzzle using a **backtracking algorithm**.  
It takes an unsolved grid (with 0s as blanks) and fills it with valid numbers that satisfy Sudoku rules.

---

## 📂 File Structure
```
sudoku_solver/
│
├── main.py              
├── solver.py            
├── sudoku_input.py      
└── README.md
```

---

## ▶️ How to Run
1. Open the folder in VS Code or any Python IDE.
2. Run the program:
   ```bash
   python main.py
   ```
3. You’ll see the input grid and the solved Sudoku printed in the console.

---

## 🧠 Algorithm Used
This solver uses **Backtracking**, a depth-first search approach that tries numbers recursively until the puzzle is solved.

---

## 📸 Output Example
### Input Puzzle
```
5 3 . | . 7 . | . . .
6 . . | 1 9 5 | . . .
. 9 8 | . . . | . 6 .
------+-------+------
8 . . | . 6 . | . . 3
4 . . | 8 . 3 | . . 1
7 . . | . 2 . | . . 6
------+-------+------
. 6 . | . . . | 2 8 .
. . . | 4 1 9 | . . 5
. . . | . 8 . | . 7 9
```

### Solved Puzzle
```
5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
------+-------+------
8 5 9 | 7 6 1 | 4 2 3
4 2 6 | 8 5 3 | 7 9 1
7 1 3 | 9 2 4 | 8 5 6
------+-------+------
9 6 1 | 5 3 7 | 2 8 4
2 8 7 | 4 1 9 | 6 3 5
3 4 5 | 2 8 6 | 1 7 9
```

---

## 💡 Note
You can modify the Sudoku puzzle inside `sudoku_input.py` for testing different inputs.
