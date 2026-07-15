import tkinter as tk
from tkinter import messagebox

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        
        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Weight and height must be positive numbers.")
            return
            
        bmi = weight / (height ** 2)
        
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obese"
            
        result_label.config(text=f"Your BMI is: {bmi:.2f}\nCategory: {category}")
        
    except ValueError:
        messagebox.showerror("Error", "Invalid input. Please enter numerical values.")

root = tk.Tk()
root.title("BMI Calculator")
root.geometry("300x300")
root.resizable(False, False)

# Main frame with padding
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(expand=True, fill='both')

# Title
title_label = tk.Label(frame, text="BMI Calculator", font=("Arial", 16, "bold"))
title_label.pack(pady=(0, 15))

# Weight
weight_label = tk.Label(frame, text="Weight (kg):", font=("Arial", 10))
weight_label.pack()
weight_entry = tk.Entry(frame, font=("Arial", 10), justify="center")
weight_entry.pack(pady=5)

# Height
height_label = tk.Label(frame, text="Height (m):", font=("Arial", 10))
height_label.pack()
height_entry = tk.Entry(frame, font=("Arial", 10), justify="center")
height_entry.pack(pady=5)

# Calculate Button
calc_button = tk.Button(frame, text="Calculate", command=calculate_bmi, font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", activebackground="#45a049", activeforeground="white", width=15)
calc_button.pack(pady=15)

# Result
result_label = tk.Label(frame, text="", font=("Arial", 11, "bold"), fg="#333333")
result_label.pack(pady=5)

root.mainloop()
