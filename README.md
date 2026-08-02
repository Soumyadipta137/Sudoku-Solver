# Sudoku Solver

A Python implementation of a Sudoku solver that combines **constraint propagation** with **Depth-First Search (DFS) backtracking** to solve Sudoku puzzles efficiently.

This project was built while studying classical Artificial Intelligence search techniques (CS50 AI). Rather than relying solely on brute force, the solver first eliminates impossible values using Sudoku constraints and only performs search when logical inference alone is insufficient.

---

## Features

- Solves standard 9×9 Sudoku puzzles
- Constraint propagation using Sudoku rules
- DFS backtracking search
- Minimum Remaining Values (MRV) heuristic for branch ordering
- Automatic validation against known solutions
- Loads random Sudoku puzzles from a CSV dataset using Pandas
- Displays intermediate solving steps and final board
- Reports search path information for solved puzzles

---

## Algorithm

The solver works in two phases.

### 1. Constraint Propagation

For every empty cell, the solver determines all valid candidates by checking:

- Row constraints
- Column constraints
- 3×3 sub-grid constraints

If a cell has only one possible value remaining, it is filled immediately.

This process is repeated until no additional cells can be inferred.

---

### 2. Depth-First Search

If the puzzle is still incomplete, the solver begins a DFS search.

The next branching cell is chosen using the **Minimum Remaining Values (MRV)** heuristic, selecting the cell with the fewest remaining candidates.

For each candidate:

1. Create a new board state
2. Apply constraint propagation again
3. Continue recursively
4. Backtrack if a contradiction is reached

This combination greatly reduces the search space compared to naive brute-force search.

---

## Technologies

- Python
- Pandas
- Object-Oriented Programming

---

## Dataset

The solver was tested using a publicly available Sudoku dataset containing puzzles and their corresponding solutions.

(The dataset is intentionally not included in this repository due to its large size.)

---

## Example Output

```
Initial Puzzle

+-------+-------+-------+
| 9     |   2   | 3   5 |
|   4   | 9 5   | 7 6 8 |
|   5   | 7   4 |   9   |
+-------+-------+-------+
| 2     | 3     |   7   |
|       |     2 |   1 3 |
| 3 8   | 5   7 | 6 2   |
+-------+-------+-------+
| 7     | 2 3 5 |   8   |
|   2 5 |       |     6 |
|       | 4   9 | 2     |
+-------+-------+-------+
Steps....
+-------+-------+-------+
| 9     |   2   | 3 4 5 |
| 1 4 2 | 9 5 3 | 7 6 8 |
|   5   | 7   4 | 1 9 2 |
+-------+-------+-------+
| 2     | 3     |   7   |
|       |     2 |   1 3 |
| 3 8   | 5   7 | 6 2   |
+-------+-------+-------+
| 7     | 2 3 5 |   8   |
|   2 5 |       |   3 6 |
|       | 4   9 | 2 5   |
+-------+-------+-------+
+-------+-------+-------+
| 9 7   |   2   | 3 4 5 |
| 1 4 2 | 9 5 3 | 7 6 8 |
|   5   | 7   4 | 1 9 2 |
+-------+-------+-------+
| 2     | 3     |   7   |
|       |     2 |   1 3 |
| 3 8   | 5   7 | 6 2   |
+-------+-------+-------+
| 7     | 2 3 5 |   8   |
|   2 5 |       |   3 6 |
|       | 4   9 | 2 5   |
+-------+-------+-------+
+-------+-------+-------+
| 9 7 8 | 1 2 6 | 3 4 5 |
| 1 4 2 | 9 5 3 | 7 6 8 |
| 6 5 3 | 7 8 4 | 1 9 2 |
+-------+-------+-------+
| 2 1 6 | 3 9 8 | 5 7 4 |
| 5 9 7 | 6 4 2 | 8 1 3 |
| 3 8 4 | 5 1 7 | 6 2 9 |
+-------+-------+-------+
| 7 6 9 | 2 3 5 | 4 8 1 |
| 4 2 5 | 8 7 1 | 9 3 6 |
| 8 3 1 | 4 6 9 | 2 5 7 |
+-------+-------+-------+
True| States Explored= 0 2->2->0
```

---

## Project Structure

```
Node
├── Sudoku board
├── Constraint propagation
├── Candidate generation
├── Frontier generation (MRV)
├── DFS state expansion
└── Solution verification
```

---

## Future Improvements

- Faster propagation techniques (hidden singles, naked pairs, etc.)
- GUI interface
- Performance benchmarking
- Visualization of the search tree
- Multiple search strategies for comparison

---

## What I Learned

This project helped me understand how classical AI search algorithms combine logical inference with backtracking search.

Key concepts explored include:

- Constraint propagation
- Depth-First Search
- Backtracking
- Heuristic search
- State-space exploration
- Object-oriented program design