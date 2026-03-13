import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("400x450")

# Title
title = tk.Label(root, text="Student Registration Form", font=("Arial", 16))
title.pack(pady=10)

# Name
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root, width=30)
name_entry.pack()

# Age
tk.Label(root, text="Age").pack()
age_entry = tk.Entry(root, width=30)
age_entry.pack()

# Gender
tk.Label(root, text="Gender").pack()
gender_var = tk.StringVar()
tk.Radiobutton(root, text="Male", variable=gender_var, value="Male").pack()
tk.Radiobutton(root, text="Female", variable=gender_var, value="Female").pack()

# Course
tk.Label(root, text="Course").pack()
course_entry = tk.Entry(root, width=30)
course_entry.pack()

# Phone
tk.Label(root, text="Phone Number").pack()
phone_entry = tk.Entry(root, width=30)
phone_entry.pack()

# Address
tk.Label(root, text="Address").pack()
address_entry = tk.Text(root, height=3, width=30)
address_entry.pack()

# Submit function
def submit():
    name = name_entry.get()
    age = age_entry.get()
    gender = gender_var.get()
    course = course_entry.get()
    phone = phone_entry.get()
    address = address_entry.get("1.0", tk.END)

    messagebox.showinfo("Success", "Registration Submitted")

# Reset function
def reset():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_entry.delete("1.0", tk.END)
    gender_var.set("")

# Buttons
tk.Button(root, text="Submit", command=submit).pack(pady=5)
tk.Button(root, text="Reset", command=reset).pack(pady=5)

root.mainloop()