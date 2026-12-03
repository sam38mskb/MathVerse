
from tkinter import *

def open_calculator():

    root = Toplevel()
    root.geometry("350x450")
    root.title("MathVerse Calculator")
    root.resizable(False, False)
    root.configure(bg="#111827")

    def click(value):
        display.insert(END, value)

    def clear(event=None):
        display.delete(0, END)
        result.config(text="Result will appear here")

    def calculate(event=None):
        expression = display.get()

        try:
            if "+" in expression:
                parts = expression.split("+")
                answer = float(parts[0]) + float(parts[1])

            elif "-" in expression:
                parts = expression.split("-")
                answer = float(parts[0]) - float(parts[1])

            elif "*" in expression:
                parts = expression.split("*")
                answer = float(parts[0]) * float(parts[1])

            elif "/" in expression:
                parts = expression.split("/")
                num1 = float(parts[0])
                num2 = float(parts[1])

                if num2 == 0:
                    result.config(text="Error: Division by zero")
                    return

                answer = num1 / num2

            else:
                result.config(text="Invalid input")
                return

            result.config(text=f"Result: {answer}")

        except ValueError:
            result.config(text="Error: Invalid input")

    def backspace(event=None):
        current = display.get()
        display.delete(0, END)
        display.insert(0, current[:-1])

    def keyboard_input(event):
        value = event.char

        if value in "0123456789+-*/.":
            display.insert(END, value)

    display = Entry(
        root, font=("Arial", 24), justify="right",
        bd=0, bg="#1F2937", fg="#FFFFFF",
        insertbackground="#34D399", relief="flat"
    )
    display.pack(fill=X, padx=10, pady=15, ipady=12)

    result = Label(
        root, text="Result will appear here",
        font=("Arial", 16), fg="#34D399",
        bg="#111827", anchor="e"
    )
    result.pack(fill="x", padx=15, pady=10)

    frame = Frame(root, bg="#111827")
    frame.pack(expand=True, fill=BOTH, padx=10, pady=10)

    buttons = [
        ["7", "8", "9", "/"],
        ["4", "5", "6", "*"],
        ["1", "2", "3", "-"],
        ["C", "0", "=", "+"]
    ]

    for i in range(4):
        frame.grid_rowconfigure(i, weight=1)
        frame.grid_columnconfigure(i, weight=1)

        for j in range(4):
            value = buttons[i][j]

            btn = Button(
                frame, text=value,
                font=("Arial", 18),
                command=lambda x=value: click(x),
                bg="#1F2937", fg="white",
                activebackground="#374151",
                activeforeground="white",
                relief="flat", bd=0, cursor="hand2"
            )

            if value == "C":
                btn.config(command=clear, bg="#DC2626")
            elif value == "=":
                btn.config(command=calculate, bg="#16A34A")
            elif value in ["+", "-", "*", "/"]:
                btn.config(bg="#374151")

            btn.grid(row=i, column=j, sticky="nsew",
                     padx=5, pady=5)

    root.bind("<Return>", calculate)
    root.bind("<BackSpace>", backspace)
    root.bind("<Escape>", clear)
    root.bind("<Key>", keyboard_input)

    root.focus_set()
