
import tkinter as tk
from tkinter import messagebox, ttk
from data import conditions_db

def match_conditions(user_symptoms):
    probable_conditions = []

    for condition, info in conditions_db.items():
        match_count = len(set(user_symptoms) & set(info["symptoms"]))
        if match_count > 0:
            probable_conditions.append((condition, match_count))

    probable_conditions.sort(key=lambda x: x[1], reverse=True)
    return probable_conditions

def check_symptoms():
    symptoms = entry.get().lower()

    if not symptoms:
        messagebox.showwarning("Input Error", "Please enter symptoms first.")
        return

    user_symptoms = [s.strip() for s in symptoms.split(",")]
    results = match_conditions(user_symptoms)

    output_frame.delete(*output_frame.get_children())  # Clear table

    if not results:
        messagebox.showinfo("No Match Found", "No probable conditions found. Try different symptoms.")
        return

    for condition, score in results:
        advice = conditions_db[condition]["advice"]
        output_frame.insert("", "end", values=(condition, f"{score}", advice))

def animate_title():
    global color_flag
    colors = ["#1E88E5", "#0D47A1"]
    title.config(fg=colors[color_flag])
    color_flag = 1 - color_flag
    title.after(700, animate_title)

app = tk.Tk()
app.title("Symptom Checker - Interactive Edition")
app.geometry("800x600")
app.config(bg="#E3F2FD")

color_flag = 0

# Title Label
title = tk.Label(app, text="🩺 Symptom Checker  🩺",
                 font=("Arial", 24, "bold"), bg="#E3F2FD")
title.pack(pady=15)
animate_title()

# Input Frame
input_frame = tk.Frame(app, bg="#E3F2FD")
input_frame.pack(pady=10)

label = tk.Label(input_frame, text="Enter symptoms (comma separated):",
                 font=("Arial", 14), bg="#E3F2FD")
label.grid(row=0, column=0, padx=5, pady=5)

entry = tk.Entry(input_frame, width=50, font=("Arial", 14))
entry.grid(row=0, column=1, padx=10)

btn = tk.Button(app, text="Analyze Symptoms", command=check_symptoms,
                bg="#1976D2", fg="white", font=("Arial", 14, "bold"),
                width=20, relief="flat")
btn.pack(pady=15)

# Output Table
columns = ("Condition", "Match Score", "Recommendation")

output_frame = ttk.Treeview(app, columns=columns, show="headings", height=10)
for col in columns:
    output_frame.heading(col, text=col)
    output_frame.column(col, width=200)

output_frame.pack(pady=20)

app.mainloop()
