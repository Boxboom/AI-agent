import tkinter as tk
import math
import ast

# Create main window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("400x600")

# Create a frame
frame = tk.Frame(root, bg="lightgray", padx=10, pady=10)
frame.pack(expand=True, fill="both")

# Entry field
entry = tk.Entry(frame, font=("Arial", 20), borderwidth=2, relief="solid", justify="right")
entry.pack(pady=10, fill="both")

# History log
history = []

# Memory storage
memory = None

def append_to_entry(text):
    """Append the clicked button's text to the entry field."""
    current_text = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current_text + text)

def clear_entry():
    """Clear the entry field."""
    entry.delete(0, tk.END)

def safe_eval(expression):
    """Evaluate expressions safely."""
    try:
        tree = ast.parse(expression, mode='eval')
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Expression, ast.Num, ast.BinOp, ast.UnaryOp)):
                raise ValueError("Unsafe operation detected.")
        return eval(expression)
    except Exception:
        return "Error"

def calculate():
    """Evaluate and display result in the entry field."""
    try:
        expression = entry.get()
        result = safe_eval(expression)  
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
        history.append(f"{expression} = {result}")
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

# Define buttons with correct functionality
buttons = [
    ("7", lambda: append_to_entry("7")), ("8", lambda: append_to_entry("8")), ("9", lambda: append_to_entry("9")), ("/", lambda: append_to_entry("/")),
    ("4", lambda: append_to_entry("4")), ("5", lambda: append_to_entry("5")), ("6", lambda: append_to_entry("6")), ("*", lambda: append_to_entry("*")),
    ("1", lambda: append_to_entry("1")), ("2", lambda: append_to_entry("2")), ("3", lambda: append_to_entry("3")), ("-", lambda: append_to_entry("-")),
    ("0", lambda: append_to_entry("0")), (".", lambda: append_to_entry(".")), ("+", lambda: append_to_entry("+")), ("=", calculate),
    ("C", clear_entry)
]

# Frame for buttons
button_frame = tk.Frame(frame)
button_frame.pack()

for i, (text, command) in enumerate(buttons):
    btn = tk.Button(button_frame, text=text, font=("Arial", 16), width=6, height=2, command=command)
    btn.grid(row=i//4, column=i%4)

# Run the application
root.mainloop()

