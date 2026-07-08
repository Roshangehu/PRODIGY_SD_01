import tkinter as tk
from tkinter import ttk, messagebox

from converter import *


# ---------------- Convert Function ---------------- #

def convert_temperature():
    try:
        temp = float(entry_temp.get())
        unit = unit_var.get()

        if not validate_temperature(temp, unit):
            messagebox.showerror(
                "Invalid Temperature",
                "Temperature cannot be below absolute zero!"
            )
            return

        if unit == "C":
            result1 = f"Fahrenheit : {celsius_to_fahrenheit(temp):.2f} °F"
            result2 = f"Kelvin      : {celsius_to_kelvin(temp):.2f} K"

        elif unit == "F":
            result1 = f"Celsius     : {fahrenheit_to_celsius(temp):.2f} °C"
            result2 = f"Kelvin      : {fahrenheit_to_kelvin(temp):.2f} K"

        else:
            result1 = f"Celsius     : {kelvin_to_celsius(temp):.2f} °C"
            result2 = f"Fahrenheit : {kelvin_to_fahrenheit(temp):.2f} °F"

        output_label.config(text=result1 + "\n" + result2)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")


# ---------------- Clear Function ---------------- #

def clear_fields():
    entry_temp.delete(0, tk.END)
    output_label.config(text="")
    unit_var.set("C")


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Temperature Converter")
root.geometry("450x350")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Temperature Converter",
    font=("Arial", 18, "bold")
)
title.pack(pady=15)

tk.Label(root, text="Enter Temperature:", font=("Arial", 12)).pack()

entry_temp = ttk.Entry(root, width=25)
entry_temp.pack(pady=5)

unit_var = tk.StringVar(value="C")

frame = tk.Frame(root)
frame.pack(pady=10)

ttk.Radiobutton(frame, text="Celsius", variable=unit_var, value="C").grid(row=0, column=0, padx=10)
ttk.Radiobutton(frame, text="Fahrenheit", variable=unit_var, value="F").grid(row=0, column=1, padx=10)
ttk.Radiobutton(frame, text="Kelvin", variable=unit_var, value="K").grid(row=0, column=2, padx=10)

ttk.Button(root, text="Convert", command=convert_temperature).pack(pady=10)

ttk.Button(root, text="Clear", command=clear_fields).pack()

output_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    fg="blue",
    justify="left"
)
output_label.pack(pady=20)

root.mainloop()