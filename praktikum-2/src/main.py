
import tkinter as tk

from algorithms.solver import solve_knights_tour
from visualization.gui import KnightTourApp


def main():
    root = tk.Tk()

    app = KnightTourApp(root, solve_knights_tour)

    root.mainloop()


if __name__ == "__main__":
    main()
