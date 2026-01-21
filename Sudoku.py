import tkinter as tk
from tkinter import messagebox

# ---------------- Sudoku Logic (UNCHANGED) ----------------

def solve_sudoku(grid):
    empty = find_empty(grid)
    if not empty:
        return True

    r, c = empty
    for num in range(1, 10):
        if is_valid(grid, r, c, num):
            grid[r][c] = num
            if solve_sudoku(grid):
                return True
            grid[r][c] = 0
    return False

def find_empty(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return r, c
    return None

def is_valid(grid, row, col, num):
    if num in grid[row]:
        return False

    for r in range(9):
        if grid[r][col] == num:
            return False

    box_r = (row // 3) * 3
    box_c = (col // 3) * 3
    for r in range(3):
        for c in range(3):
            if grid[box_r + r][box_c + c] == num:
                return False

    return True

# ---------------- MODERN LIGHT UI ----------------

class SudokuGUI:
    def __init__(self, root):
        self.root = root
        root.title("Sudoku Solver")
        root.geometry("500x600")
        root.resizable(False, False)
        root.configure(bg="#f4f6f8")

        title = tk.Label(
            root,
            text="Sudoku Solver",
            font=("Arial", 22, "bold"),
            fg="#1f4bd8",
            bg="#f4f6f8"
        )
        title.pack(pady=15)

        self.board_frame = tk.Frame(root, bg="black")
        self.board_frame.pack(pady=10)

        self.cells = []

        for r in range(9):
            row = []
            for c in range(9):
                var = tk.StringVar()

                entry = tk.Entry(
                    self.board_frame,
                    textvariable=var,
                    width=2,
                    font=("Arial", 20),
                    justify="center",
                    bd=1,
                    relief="solid",
                    validate="key",
                    validatecommand=(root.register(self.validate_input), "%S")
                )

                entry.grid(
                    row=r,
                    column=c,
                    ipadx=10,
                    ipady=10,
                    padx=(3 if c % 3 == 0 else 1),
                    pady=(3 if r % 3 == 0 else 1)
                )

                row.append(var)
            self.cells.append(row)

        control_frame = tk.Frame(root, bg="#f4f6f8")
        control_frame.pack(pady=20)

        solve_btn = tk.Button(
            control_frame,
            text="Solve Sudoku",
            command=self.solve_and_display,
            font=("Arial", 13, "bold"),
            bg="#1f4bd8",
            fg="white",
            padx=25,
            pady=8,
            bd=0,
            cursor="hand2"
        )
        solve_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(
            control_frame,
            text="Clear Grid",
            command=self.clear_grid,
            font=("Arial", 13, "bold"),
            bg="#e63946",
            fg="white",
            padx=25,
            pady=8,
            bd=0,
            cursor="hand2"
        )
        clear_btn.grid(row=0, column=1, padx=10)

        footer = tk.Label(
            root,
            text="Enter numbers (1–9). Leave blank for empty cells.",
            font=("Arial", 10),
            fg="#555",
            bg="#f4f6f8"
        )
        footer.pack(pady=10)

    # -------- GUI FUNCTIONS --------

    def validate_input(self, value):
        return value.isdigit() and len(value) == 1 or value == ""

    def get_grid(self):
        grid = []
        for r in range(9):
            row = []
            for c in range(9):
                v = self.cells[r][c].get()
                row.append(int(v) if v.isdigit() else 0)
            grid.append(row)
        return grid

    def set_grid(self, grid):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].set(grid[r][c])

    def solve_and_display(self):
        grid = self.get_grid()

        for r in range(9):
            for c in range(9):
                if grid[r][c] != 0:
                    temp = [row[:] for row in grid]
                    num = temp[r][c]
                    temp[r][c] = 0
                    if not is_valid(temp, r, c, num):
                        messagebox.showerror("Error", "Invalid Sudoku Input")
                        return

        if solve_sudoku(grid):
            self.set_grid(grid)
            messagebox.showinfo("Solved", "Sudoku solved successfully!")
        else:
            messagebox.showerror("No Solution", "This Sudoku cannot be solved")

    def clear_grid(self):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].set("")

# ---------------- RUN APP ----------------

if __name__ == "__main__":
    root = tk.Tk()
    SudokuGUI(root)
    root.mainloop()
