# 🧩 Sudoku SAT Solver

Solves Sudoku in Python by encoding the puzzle as a boolean satisfiability (SAT) problem, solved with the [Glucose](https://www.labri.fr/perso/lsimon/research/glucose/) solver through [PySAT](https://pysathq.github.io/).

## 🧠 How it works

Each possibility "value `v` is in cell `(i, j)`" becomes a propositional variable, named with the format:

```
value_row_col_quadrantI_quadrantJ
```

Example: `7_1_2_3_2` means the number 7 is at position (1, 2) of quadrant (3, 2).

That gives 9 × 9 × 9 = **729 variables**. The Sudoku rules are encoded as clauses in conjunctive normal form (CNF):

- **Cell uniqueness:** a cell can't hold two different values.
- **Cell filled:** every cell has at least one value from 1 to 9.
- **Quadrant:** each value appears in every 3×3 quadrant.
- **Row:** each value appears in every row.
- **Column:** each value appears in every column.
- **Clues:** the numbers given in the puzzle are added as unit clauses.

If the formula is satisfiable, the model returned by the solver is the Sudoku solution.

## 📦 Requirements

- Python 3.8+
- python-sat

```bash
uv add python-sat
```

## 🚀 Usage

1. Fill in the `lines` dictionary with the puzzle clues, using the variable format above.
2. Uncomment the `teste FINAL` block at the end of the file.
3. Run:

```bash
python sudoku.py (or python3 on mac/linux)
```

## 🖥️ Example output

```
┌───────┬───────┬───────┐
│ 5 3 4 │ 6 7 8 │ 9 1 2 │
│ 6 7 2 │ 1 9 5 │ 3 4 8 │
│ 1 9 8 │ 3 4 2 │ 5 6 7 │
├───────┼───────┼───────┤
│ 8 5 9 │ 7 6 1 │ 4 2 3 │
│ 4 2 6 │ 8 5 3 │ 7 9 1 │
│ 7 1 3 │ 9 2 4 │ 8 5 6 │
├───────┼───────┼───────┤
│ 9 6 1 │ 5 3 7 │ 2 8 4 │
│ 2 8 7 │ 4 1 9 │ 6 3 5 │
│ 3 4 5 │ 2 8 6 │ 1 7 9 │
└───────┴───────┴───────┘
```

## 🧪 Tests

The code includes commented-out test cases for each constraint (repeated values in a cell, quadrant, row and column, plus valid cases). To run one, uncomment the desired block and execute the script.
