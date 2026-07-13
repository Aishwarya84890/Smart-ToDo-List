import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

FILE_NAME = "tasks.json"

# ---------------- FILE STORAGE ----------------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        json.dump(tasks, f, indent=4)

# ---------------- SMART SUGGESTIONS ----------------
def get_suggestion(task):
    task = task.lower()
    if "study" in task or "exam" in task or "assignment" in task:
        return ("💡 Study Suggestion:\n- Use Pomodoro Technique\n- Focus on one subject at a time\n- Avoid distractions")
    elif "gym" in task or "workout" in task or "exercise" in task:
        return ("💡 Gym Suggestion:\n- Workout in the morning\n- Drink water before & after\n- Avoid eating immediately before/after workout")
    elif "watch" in task or "series" in task or "movie" in task:
        return ("💡 Entertainment Suggestion:\n- Limit watching to 1 hr\n- Take breaks\n- Prefer light content if tired")
    elif "project" in task or "coding" in task:
        return ("💡 Project Suggestion:\n- Break into small steps\n- Start with easiest part\n- Track progress daily")
    else:
        return ("💡 General Suggestion:\n- Stay consistent\n- Take small breaks\n- Reward yourself after tasks")

# ---------------- ADD TASK ----------------
def add_task():
    task = task_entry.get()
    deadline = deadline_entry.get()
    priority = priority_var.get()
    duration = duration_entry.get()

    if not task or not deadline or not duration:
        messagebox.showwarning("Warning", "Fill all fields")
        return

    try:
        datetime.strptime(deadline, "%Y-%m-%d")
        duration = int(duration)
    except:
        messagebox.showerror("Error", "Invalid input")
        return

    progress = [False] * duration
    suggestion = get_suggestion(task)

    tasks.append({
        "task": task,
        "deadline": deadline,
        "priority": priority,
        "duration": duration,
        "progress": progress,
        "suggestion": suggestion
    })

    save_tasks(tasks)

    messagebox.showinfo("Task Added", f"Task added successfully!\n\nSuggestion:\n{suggestion}")

    task_entry.delete(0, tk.END)
    deadline_entry.delete(0, tk.END)   # Fixed: was "deadlineentry" (missing underscore)
    duration_entry.delete(0, tk.END)   # Fixed: removed duplicate & typo "duration__entry"

# ---------------- SHOW TASKS ----------------
def show_tasks():
    listbox.delete(0, tk.END)
    for i, task in enumerate(tasks):
        completed_days = sum(task["progress"])
        total_days = task["duration"]
        text = f"{i+1}. {task['task']} ({completed_days}/{total_days} days) [{task['priority']}]"
        listbox.insert(tk.END, text)

# ---------------- MARK DAY COMPLETE ----------------
def mark_day():
    selected = listbox.curselection()
    if not selected:                   # Fixed: removed leading space before "if"
        messagebox.showwarning("Warning", "Select a task")
        return

    index = selected[0]
    task = tasks[index]

    for i in range(len(task["progress"])):
        if not task["progress"][i]:
            task["progress"][i] = True
            break

    save_tasks(tasks)
    show_tasks()
    messagebox.showinfo("Done", "Marked today's progress ✅")

# ---------------- DELETE TASK ----------------
def delete_task():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Select a task to delete")
        return

    index = selected[0]
    confirm = messagebox.askyesno("Confirm", "Delete selected task?")
    if confirm:
        tasks.pop(index)
        save_tasks(tasks)
        show_tasks()

# ---------------- GUI ----------------
root = tk.Tk()
root.title("To-Do Tracker")
root.geometry("450x520")
root.configure(bg="#ffe6f0")

tasks = load_tasks()

tk.Label(root, text="Daily Task Tracker", font=("Arial", 16, "bold"), bg="#ffe6f0", fg="#cc0066").pack(pady=10)
tk.Label(root, text="Task", bg="#ffe6f0").pack()
task_entry = tk.Entry(root, width=30)
task_entry.pack()

tk.Label(root, text="Deadline (YYYY-MM-DD)", bg="#ffe6f0").pack()
deadline_entry = tk.Entry(root, width=30)
deadline_entry.pack()

tk.Label(root, text="Duration (days)", bg="#ffe6f0").pack()
duration_entry = tk.Entry(root, width=30)
duration_entry.pack()

tk.Label(root, text="Priority", bg="#ffe6f0").pack()
priority_var = tk.StringVar()
priority_var.set("Medium")

tk.OptionMenu(root, priority_var, "High", "Medium", "Low").pack(pady=5)

tk.Button(root, text="Add Task", command=add_task, bg="#ff66a3", fg="white").pack(pady=5)
tk.Button(root, text="Show Tasks", command=show_tasks, bg="#ff99cc").pack(pady=5)
tk.Button(root, text="Mark Today's Progress", command=mark_day, bg="#ffb3d9").pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task, bg="#ff4d88", fg="white").pack(pady=5)

listbox = tk.Listbox(root, width=55, height=12)
listbox.pack(pady=10)

# ---------------- RUN APP ----------------
root.mainloop()