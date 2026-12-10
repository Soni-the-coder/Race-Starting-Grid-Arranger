import tkinter as tk

DRIVERS = ["Lewis Hamilton", "Max Verstappen", "Charles Leclerc", "Lando Norris", "Carlos Sainz", "George Russell"]

def refresh_listbox():
    listbox.delete(0, tk.END)
    for d in drivers:
        listbox.insert(tk.END, d)

def refresh_grid():
    for i, label in enumerate(grid_labels):
        label.config(text=f"P{i+1}:  {drivers[i]}")

def refresh():
    refresh_listbox()
    refresh_grid()

def move_up():
    i = listbox.curselection()
    if not i or i[0] == 0:
        return
    i = i[0]
    drivers[i], drivers[i-1] = drivers[i-1], drivers[i]
    refresh()
    listbox.selection_set(i-1)

def move_down():
    i = listbox.curselection()
    if not i or i[0] == len(drivers) - 1:
        return
    i = i[0]
    drivers[i], drivers[i+1] = drivers[i+1], drivers[i]
    refresh()
    listbox.selection_set(i+1)

def reset_grid():
    global drivers
    drivers[:] = list(DRIVERS)
    refresh()

root = tk.Tk()
root.title("Race Starting Grid Arranger")
root.resizable(False, False)

drivers = list(DRIVERS)

# ── Left panel ──────────────────────────────────────────────
left = tk.Frame(root, padx=10, pady=10)
left.pack(side=tk.LEFT)

tk.Label(left, text="Driver Order", font=("Arial", 12, "bold")).pack()
listbox = tk.Listbox(left, height=6, width=22, font=("Arial", 11), selectmode=tk.SINGLE)
listbox.pack(pady=6)

btn_frame = tk.Frame(left)
btn_frame.pack()
tk.Button(btn_frame, text="▲ Move Up",   width=10, command=move_up).pack(side=tk.LEFT, padx=4)
tk.Button(btn_frame, text="▼ Move Down", width=10, command=move_down).pack(side=tk.LEFT, padx=4)

tk.Button(left, text="Reset Grid", width=22, bg="#d9534f", fg="white",
          font=("Arial", 10, "bold"), command=reset_grid).pack(pady=10)

# ── Right panel ─────────────────────────────────────────────
right = tk.Frame(root, padx=10, pady=10, bg="#1a1a2e")
right.pack(side=tk.RIGHT, fill=tk.BOTH)

tk.Label(right, text="🏁 Starting Grid", font=("Arial", 12, "bold"),
         bg="#1a1a2e", fg="white").pack(pady=(0, 6))

grid_labels = []
slot_colors = ["#f1c40f", "#bdc3c7", "#cd7f32"] + ["#2c3e50"] * 3
for i in range(6):
    lbl = tk.Label(right, text="", font=("Arial", 11, "bold"),
                   bg=slot_colors[i], fg="black" if i < 3 else "white",
                   width=26, anchor="w", padx=8, pady=4, relief=tk.RIDGE)
    lbl.pack(pady=2)
    grid_labels.append(lbl)

refresh()
root.mainloop()
