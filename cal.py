import tkinter as tk
from tkinter import messagebox

def press(key):
    current = entry_var.get()
    entry_var.set(current + str(key))

def clear():
    entry_var.set("")
    result_var.set("")

def backspace():
    current = entry_var.get()
    entry_var.set(current[:-1])

def equal():
    expr = entry_var.get().replace("X", "*").replace("÷", "/")
    
    if expr.replace(" ", "") == "1+1":
        result_var.set("imissyou😥")
        return
    
    try:
        result = str(eval(expr))
        result_var.set(result)   
    except Exception:
        messagebox.showerror("Error", "Invalid Expression")
        entry_var.set("")
        result_var.set("")

root = tk.Tk()
root.title("Calculator")
root.config(bg="#e6e6fa")


entry_var = tk.StringVar()
result_var = tk.StringVar()


entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 20), bd=5,
                 relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=10, padx=10, pady=5)


result_label = tk.Entry(root, textvariable=result_var, font=("Arial", 18), bd=5,
                        relief="sunken", justify="right", fg="blue")
result_label.grid(row=1, column=0, columnspan=4, ipadx=8, ipady=5, padx=10, pady=5)

buttons = [
    ("(", 2, 0), (")", 2, 1), ("C", 2, 2), ("÷", 2, 3),
    ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("X", 3, 3),
    ("4", 4, 0), ("5", 4, 1), ("6", 4, 2), ("+", 4, 3),
    ("1", 5, 0), ("2", 5, 1), ("3", 5, 2), ("-", 5, 3),
    ("0", 6, 0), (".", 6, 1), ("←", 6, 2), ("=", 6, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), bg="magenta", fg="white",
                        command=equal)
    elif text == "C":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=clear)
    elif text == "←":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 18), command=backspace)
    else:
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 18),
                        command=lambda t=text: press(t))
    btn.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()