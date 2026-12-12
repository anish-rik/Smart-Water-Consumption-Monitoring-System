import csv
from datetime import datetime
import os
import tkinter as tk
from tkinter import messagebox, ttk

FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "water_data.csv")
DAILY_LIMIT = 500.0  # Threshold in liters for excessive consumption
STABLE_TOLERANCE_PERCENT = 5.0


# 1. Initialize CSV file with headers if it doesn't exist
def init_csv():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Household_ID", "Date", "Liters", "Status"])


# 2. Record daily consumption and check for excessive usage
def add_record():
    hh_id = entry_id.get().strip()
    date = entry_date.get().strip()
    liters_str = entry_liters.get().strip()

    if not hh_id or not date or not liters_str:
        messagebox.showerror("Input Error", "All fields are required.")
        return

    try:
        datetime.strptime(date, "%d-%m-%Y")
    except ValueError:
        messagebox.showerror(
            "Input Error", "Enter a valid date in DD-MM-YYYY format."
        )
        return

    try:
        liters = float(liters_str)
        if liters <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror(
            "Input Error", "Enter a valid positive number for liters."
        )
        return

    # Check threshold and generate conservation alert
    if liters > DAILY_LIMIT:
        status = "EXCESSIVE"
        messagebox.showwarning(
            "Conservation Alert!",
            f"High usage detected for {hh_id} ({liters} L)!\n"
            f"Limit is {DAILY_LIMIT} L/day.\n"
            "Tip: Check for leaking taps and reduce shower duration.",
        )
    else:
        status = "NORMAL"

    # Save to CSV
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([hh_id, date, liters, status])

    # Clear inputs and refresh table
    entry_id.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    entry_liters.delete(0, tk.END)
    load_records()
    messagebox.showinfo("Success", "Water consumption record saved.")


# 3. Load all CSV records into the GUI table
def load_records():
    for row in tree.get_children():
        tree.delete(row)

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="r") as file:
            reader = csv.reader(file)
            next(reader, None)  # Skip header row
            for row in reader:
                if len(row) == 4:
                    tree.insert("", tk.END, values=row)


# 4. Calculate usage trend for a specific household
def analyze_trend():
    target_id = entry_search.get().strip()
    if not target_id:
        messagebox.showerror(
            "Input Error", "Enter a Household ID to analyze trends."
        )
        return

    readings = []
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            if len(row) == 4 and row[0].lower() == target_id.lower():
                try:
                    readings.append(float(row[2]))
                except (TypeError, ValueError):
                    continue

    if not readings:
        lbl_result.config(text=f"No records found for '{target_id}'.")
        return

    total = sum(readings)
    avg = total / len(readings)
    latest = readings[-1]

    if len(readings) < 2:
        trend = "Insufficient data (need 2+ entries)"
    elif abs(latest - avg) <= avg * (STABLE_TOLERANCE_PERCENT / 100):
        trend = "STABLE (Within 5% of average)"
    elif latest > avg:
        trend = "INCREASING (Above average)"
    elif latest < avg:
        trend = "DECREASING (Below average)"

    lbl_result.config(
        text=f"Household: {target_id} | Days: {len(readings)} | "
        f"Total: {total:.1f} L | Avg: {avg:.1f} L/day | Trend: {trend}"
    )


# --- GUI SETUP ---
init_csv()
root = tk.Tk()
root.title("Smart Water Consumption Monitoring System")
root.geometry("680x520")

# Input Frame
frame_input = tk.LabelFrame(
    root, text="Record Daily Consumption", padx=10, pady=10
)
frame_input.pack(fill="x", padx=15, pady=10)

tk.Label(frame_input, text="Household ID:").grid(row=0, column=0, padx=5, pady=5)
entry_id = tk.Entry(frame_input, width=15)
entry_id.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Date (DD-MM-YYYY):").grid(
    row=0, column=2, padx=5, pady=5
)
entry_date = tk.Entry(frame_input, width=15)
entry_date.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_input, text="Water Used (Liters):").grid(
    row=0, column=4, padx=5, pady=5
)
entry_liters = tk.Entry(frame_input, width=12)
entry_liters.grid(row=0, column=5, padx=5, pady=5)

btn_add = tk.Button(
    frame_input,
    text="Save Record",
    command=add_record,
    bg="#007acc",
    fg="white",
)
btn_add.grid(row=1, column=0, columnspan=6, pady=8)

# Trend Analysis Frame
frame_trend = tk.LabelFrame(
    root, text="Usage Trend & Analytics", padx=10, pady=10
)
frame_trend.pack(fill="x", padx=15, pady=5)

tk.Label(frame_trend, text="Enter Household ID:").pack(side="left", padx=5)
entry_search = tk.Entry(frame_trend, width=15)
entry_search.pack(side="left", padx=5)

btn_trend = tk.Button(frame_trend, text="Calculate Trend", command=analyze_trend)
btn_trend.pack(side="left", padx=5)

lbl_result = tk.Label(
    frame_trend,
    text="Enter an ID to view usage trends.",
    fg="#333333",
    font=("Arial", 9, "bold"),
)
lbl_result.pack(side="left", padx=10)

# Data Table Frame
frame_table = tk.LabelFrame(root, text="Consumption Logs", padx=10, pady=10)
frame_table.pack(fill="both", expand=True, padx=15, pady=10)

columns = ("Household_ID", "Date", "Liters", "Status")
tree = ttk.Treeview(frame_table, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140, anchor="center")
tree.pack(fill="both", expand=True)

load_records()
root.mainloop()