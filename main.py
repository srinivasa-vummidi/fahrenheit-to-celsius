import tkinter as tk
from tkinter import ttk

def convert():
    fahrenheit = float(fahrenheit_entry.get())
    celcius = (fahrenheit - 32) * 5
    result_label.config(text=f"Celsius to Fahrenheit : {celcius:.2f}")

root = tk.Tk()
root.title("Fahrenheit to Celsius Converter")

frame = ttk.Frame(root, padding="10")
frame.grid(row=0 , column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

fahrenheit_label = ttk.Label(frame, text="Enter temperature in Fahrenheit : ")
fahrenheit_label.grid(row=0, column=0, sticky=tk.W)

fahrenheit_entry = ttk.Entry(frame, width=15)
fahrenheit_entry.grid(row=0, column=1, sticky=tk.E)
fahrenheit_entry.focus()

convert_button = ttk.Button(frame, text="Convert", command=convert)
convert_button.grid(row=1, column=0, columnspan=2)

result_label = ttk.Label(frame, text="Celsius to Fahrenheit : ")
result_label.grid(row=2, column=0, sticky=tk.W)

root.mainloop()
