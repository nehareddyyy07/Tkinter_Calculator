import tkinter as tk

# ---------------- Window ----------------
root = tk.Tk()
root.title("Calculator")
root.geometry("380x520") 
root.resizable(False, False)
root.configure(bg="#1e1e2f")
#screen
entry = tk.Entry(
    root,
    font=("Segoe UI", 26),
    bg="#2d2d44",
    fg="white",
    bd=0,
    justify="right"
)
entry.pack(fill="x", padx=15, pady=20, ipady=15)

# functions
def press(value):
    entry.insert(tk.END, value)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def clear():
    entry.delete(0, tk.END)

# ---------------- Button Frame ----------------
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

buttons = [
    ("7", "#3b3b5c"), ("8", "#3b3b5c"), ("9", "#3b3b5c"), ("/", "#ff9500"),
    ("4", "#3b3b5c"), ("5", "#3b3b5c"), ("6", "#3b3b5c"), ("*", "#ff9500"),
    ("1", "#3b3b5c"), ("2", "#3b3b5c"), ("3", "#3b3b5c"), ("-", "#ff9500"),
    ("0", "#3b3b5c"), (".", "#3b3b5c"), ("=", "#00c896"), ("+", "#ff9500")
]

row = 0
col = 0

for text, color in buttons:
    action = calculate if text == "=" else lambda x=text: press(x)

    btn = tk.Button(
        frame,
        text=text,
        font=("Segoe UI", 18),
        width=5,
        height=2,
        bg=color,
        fg="white",
        bd=0,
        activebackground="#50507a",
        command=action
    )

    btn.grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col == 4:
        col = 0
        row += 1

# ---------------- Clear Button ----------------
clear_btn = tk.Button(
    root,
    text="Clear",
    font=("Segoe UI", 18),
    width=20,
    height=2,
    bg="#ff4d4d",
    fg="white",
    bd=0,
    activebackground="#ff1a1a",
    command=clear
)
clear_btn.pack(pady=15)

root.mainloop()
