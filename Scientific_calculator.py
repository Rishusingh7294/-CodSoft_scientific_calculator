import tkinter as tk
import math

class ScientificCalculator:
    def __init__(self, master):
        self.master = master
        master.title("Modern Scientific Calculator")
        master.geometry("400x600")
        master.configure(bg="#2e2e2e")

        self.entry = tk.Entry(master, font=("Arial", 24), bd=10, relief=tk.FLAT,
                              justify="right", bg="#1e1e1e", fg="white")
        self.entry.grid(row=0, column=0, columnspan=5, pady=10, ipadx=8, ipady=20, sticky="we")

        buttons = [
            'C', '√', '^', '/', 'sin',
            '7', '8', '9', '*', 'cos',
            '4', '5', '6', '-', 'tan',
            '1', '2', '3', '+', 'log',
            '0', '.', '(', ')', '='
        ]

        row, col = 1, 0
        for btn in buttons:
            tk.Button(master, text=btn, width=5, height=2, font=("Arial", 16),
                      command=lambda b=btn: self.on_click(b),
                      bg="#333", fg="white", activebackground="#555", activeforeground="white").grid(
                row=row, column=col, padx=5, pady=5)
            col += 1
            if col > 4:
                col = 0
                row += 1

    def on_click(self, char):
        if char == "C":
            self.entry.delete(0, tk.END)

        elif char == "=":
            try:
                expression = self.entry.get().replace("^", "**").replace("√", "math.sqrt")
                result = eval(expression, {"__builtins__": None}, math.__dict__)
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")

        elif char == "√":
            self.entry.insert(tk.END, "√(")

        elif char in ("sin", "cos", "tan", "log"):
            try:
                expression = self.entry.get()
                if expression:
                    value = float(eval(expression, {"__builtins__": None}, math.__dict__))
                    func = getattr(math, char)
                    result = func(math.radians(value)) if char in ("sin", "cos", "tan") else func(value)
                    self.entry.delete(0, tk.END)
                    self.entry.insert(tk.END, str(result))
                else:
                    self.entry.insert(tk.END, char + "(")
            except:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
        else:
            self.entry.insert(tk.END, char)

if __name__ == "__main__":
    root = tk.Tk()
    calc = ScientificCalculator(root)
    root.mainloop()
