
import tkinter as tk
from tkinter import messagebox
import sympy as sp


def open_math_toolkit():

    root = tk.Toplevel()
    root.title("MathVerse - Math Toolkit")
    root.geometry("650x500")
    root.configure(bg="#101827")
    root.resizable(False, False)

    x = sp.Symbol("x")

    heading = tk.Label(
        root,
        text="Math Toolkit",
        font=("Arial", 26, "bold"),
        fg="white",
        bg="#101827"
    )
    heading.pack(pady=20)

    tk.Label(
        root,
        text="Enter a mathematical expression in x",
        font=("Arial", 12),
        fg="#AAB8CC",
        bg="#101827"
    ).pack(pady=5)

    expression_entry = tk.Entry(
        root,
        font=("Arial", 18),
        width=30,
        justify="center"
    )
    expression_entry.pack(pady=15)

    result_label = tk.Label(
        root,
        text="Your result will appear here",
        font=("Arial", 15),
        fg="#34D399",
        bg="#101827",
        wraplength=550
    )
    result_label.pack(pady=25)

    def get_expression():
        try:
            expression = sp.sympify(expression_entry.get())
            if not expression.free_symbols.issubset({x}):
                raise ValueError("Use only the variable x.")
            return expression
        except Exception as error:
            messagebox.showerror("Invalid Expression", str(error))
            return None

    def differentiate():
        expression = get_expression()
        if expression is not None:
            answer = sp.diff(expression, x)
            result_label.config(text=f"Derivative: {answer}")

    def integrate():
        expression = get_expression()
        if expression is not None:
            answer = sp.integrate(expression, x)
            result_label.config(text=f"Integral: {answer} + C")

    def simplify():
        expression = get_expression()
        if expression is not None:
            answer = sp.simplify(expression)
            result_label.config(text=f"Simplified: {answer}")

    button_frame = tk.Frame(root, bg="#101827")
    button_frame.pack(pady=20)

    tk.Button(
        button_frame, text="Differentiate",
        command=differentiate,
        font=("Arial", 13, "bold"),
        bg="#2563EB", fg="white",
        width=15, relief="flat"
    ).grid(row=0, column=0, padx=8, pady=8)

    tk.Button(
        button_frame, text="Integrate",
        command=integrate,
        font=("Arial", 13, "bold"),
        bg="#059669", fg="white",
        width=15, relief="flat"
    ).grid(row=0, column=1, padx=8, pady=8)

    tk.Button(
        button_frame, text="Simplify",
        command=simplify,
        font=("Arial", 13, "bold"),
        bg="#7C3AED", fg="white",
        width=15, relief="flat"
    ).grid(row=1, column=0, padx=8, pady=8)

    tk.Button(
        button_frame, text="Clear",
        command=lambda: (
            expression_entry.delete(0, tk.END),
            result_label.config(text="Your result will appear here")
        ),
        font=("Arial", 13, "bold"),
        bg="#DC2626", fg="white",
        width=15, relief="flat"
    ).grid(row=1, column=1, padx=8, pady=8)
