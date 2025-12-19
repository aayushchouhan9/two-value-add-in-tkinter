import tkinter as tk
from tkinter import messagebox

def add_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 + num2
        result_label.config(text=f"Result: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

window = tk.Tk()
window.title("Addition App")
window.geometry("300x200")


tk.Label(window, text="Enter first number").pack()
entry1 = tk.Entry(window)
entry1.pack()


tk.Label(window, text="Enter second number").pack()
entry2 = tk.Entry(window)
entry2.pack()


tk.Button(window, text="Add", command=add_numbers).pack(pady=10)


result_label = tk.Label(window, text="Result:")
result_label.pack()

window.mainloop()
