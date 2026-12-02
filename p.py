"""A tiny Tkinter love-percentage calculator."""

import random
import tkinter as tk

MIN_PERCENTAGE = 0
MAX_PERCENTAGE = 100


def calculate_love() -> int:
    """Return a love percentage in the inclusive 0-100 range."""
    return random.randint(MIN_PERCENTAGE, MAX_PERCENTAGE)


def format_result(name: str, partner: str, percentage: int) -> str:
    """Format the result line shown below the form."""
    return f"{name} + {partner}: {percentage}%"


def build_ui(root: tk.Tk) -> None:
    root.geometry("400x240")
    root.title("Love Calculator")

    heading = tk.Label(root, text="Love Calculator - How much is he/she into you")
    heading.pack()

    tk.Label(root, text="Enter Your Name:").pack()
    name1 = tk.Entry(root, border=5)
    name1.pack()

    tk.Label(root, text="Enter Your Partner Name:").pack()
    name2 = tk.Entry(root, border=5)
    name2.pack()

    result = tk.Label(root, text="Love Percentage between both of You:")
    result.pack()

    def on_calculate() -> None:
        first = name1.get().strip()
        second = name2.get().strip()

        if not first or not second:
            result.config(text="Please enter both names.")
            return

        result.config(text=format_result(first, second, calculate_love()))

    tk.Button(root, text="Calculate", height=1, width=7, command=on_calculate).pack()


def main() -> None:
    root = tk.Tk()
    build_ui(root)
    root.mainloop()


if __name__ == "__main__":
    main()
