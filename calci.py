import tkinter as tk
import math

# Keep track if we're using degrees or radians
use_degrees = True

def click(button_text):
    global use_degrees
    current = entry.get()

    if button_text == "=":
        try:
            # Replace math symbols with Python functions
            expression = current.replace("√", "math.sqrt") \
                                .replace("π", str(math.pi)) \
                                .replace("^", "**")

            result = str(eval(expression))
            
            # Show result in history + keep it in entry for reuse
            history_label.config(text=current + " = " + result)
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)

        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "C":
        entry.delete(0, tk.END)
        history_label.config(text="")

    elif button_text == "⌫":  # Remove last character
        entry.delete(len(current)-1, tk.END)

    elif button_text == "log":
        try:
            value = float(current) if current else 0
            result = str(math.log10(value))
            history_label.config(text=f"log({current}) = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "%":
        try:
            value = float(current) if current else 0
            result = str(value / 100)
            history_label.config(text=f"{current}% = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "x!":
        try:
            value = int(float(current))
            result = str(math.factorial(value))
            history_label.config(text=f"{current}! = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text in ["sin", "cos", "tan"]:
        try:
            value = float(current) if current else 0
            if use_degrees:  # convert degrees to radians
                value = math.radians(value)
            if button_text == "sin":
                result = str(math.sin(value))
                func = "sin"
            elif button_text == "cos":
                result = str(math.cos(value))
                func = "cos"
            elif button_text == "tan":
                result = str(math.tan(value))
                func = "tan"

            history_label.config(text=f"{func}({current}) = {result}")
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")

    elif button_text == "Deg/Rad":
        use_degrees = not use_degrees
        mode = "Degrees" if use_degrees else "Radians"
        history_label.config(text=f"Mode: {mode}")

    else:
        entry.insert(tk.END, button_text)


# Create window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("470x600")

# History label (last line shown above entry)
history_label = tk.Label(root, text="", anchor="e", font=("Arial", 14), fg="gray")
history_label.grid(row=0, column=0, columnspan=5, sticky="nsew", padx=5)

# Input field
entry = tk.Entry(root, font=("Arial", 20), justify="right")
entry.grid(row=1, column=0, columnspan=5, sticky="nsew", padx=5, pady=5)

# Button layout
buttons = [
    ["7", "8", "9", "/", "C"],
    ["4", "5", "6", "*", "√"],
    ["1", "2", "3", "-", "π"],
    ["0", ".", "=", "+", "x!"],
    ["(", ")", "log", "%", "^"],
    ["sin", "cos", "tan", "Deg/Rad", "⌫"]
]

# Add buttons to window
for r, row in enumerate(buttons, 2):  # start from row=2
    for c, btn_text in enumerate(row):
        btn = tk.Button(root, text=btn_text, font=("Arial", 16), command=lambda t=btn_text: click(t))
        btn.grid(row=r, column=c, sticky="nsew", padx=2, pady=2)

# Make grid cells expand equally
for i in range(8):
    root.rowconfigure(i, weight=1)
for i in range(5):
    root.columnconfigure(i, weight=1)

# Run app
root.mainloop()
