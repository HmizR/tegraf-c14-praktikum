
import tkinter as tk

from visualization.gui import KnightTourApp


def main():
    root = tk.Tk()

    app = KnightTourApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()
