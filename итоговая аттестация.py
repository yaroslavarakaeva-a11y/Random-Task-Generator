import random

tasks = [
    {"name": "Прочитать статью", "type": "учёба"},
    {"name": "Сделать зарядку", "type": "спорт"},
    {"name": "Написать отчёт", "type": "работа"},
    {"name": "Посмотреть лекцию", "type": "учёба"},
    {"name": "Сходить на пробежку", "type": "спорт"},
    {"name": "Провести встречу", "type": "работа"},
]



import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class TaskGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")
        self.history = []
        self.load_history()


        self.current_task_label = tk.Label(root, text="Ваша задача появится здесь", font=("Arial", 12))
        self.current_task_label.pack(pady=10)


        self.generate_button = tk.Button(root, text="Сгенерировать задачу", command=self.generate_task)
        self.generate_button.pack(pady=5)


        self.filter_var = tk.StringVar(value="все")
        filter_frame = tk.Frame(root)
        filter_frame.pack(pady=5)
        tk.Label(filter_frame, text="Фильтр по типу:").pack(side=tk.LEFT)
        ttk.OptionMenu(filter_frame, self.filter_var, "все", "все", "учёба", "спорт", "работа", command=self.update_history_list).pack(side=tk.LEFT)


        self.history_listbox = tk.Listbox(root, width=50, height=10)
        self.history_listbox.pack(pady=10)
        self.update_history_list()


        add_frame = tk.Frame(root)
        add_frame.pack(pady=10)
        tk.Label(add_frame, text="Новая задача:").pack(side=tk.LEFT)
        self.new_task_entry = tk.Entry(add_frame, width=30)
        self.new_task_entry.pack(side=tk.LEFT, padx=5)
        tk.Label(add_frame, text="Тип:").pack(side=tk.LEFT)
        self.new_task_type = ttk.Combobox(add_frame, values=["учёба", "спорт", "работа"], state="readonly")
        self.new_task_type.set("учёба")
        self.new_task_type.pack(side=tk.LEFT, padx=5)
        tk.Button(add_frame, text="Добавить", command=self.add_task).pack(side=tk.LEFT)

    def generate_task(self):
        task = random.choice(tasks)
        self.current_task_label.config(text=f"Задача: {task['name']} ({task['type']})")
        self.history.append(task)
        self.update_history_list()
        self.save_history()

    def update_history_list(self, *args):
        self.history_listbox.delete(0, tk.END)
        filter_type = self.filter_var.get()
        for task in self.history:
            if filter_type == "все" or task["type"] == filter_type:
                self.history_listbox.insert(tk.END, f"{task['name']} ({task['type']})")

    def add_task(self):
        name = self.new_task_entry.get().strip()
        task_type = self.new_task_type.get()
        if not name:
            messagebox.showerror("Ошибка", "Название задачи не может быть пустым!")
            return
        new_task = {"name": name, "type": task_type}
        tasks.append(new_task)
        self.new_task_entry.delete(0, tk.END)
        messagebox.showinfo("Успех", "Задача добавлена!")

    def save_history(self):
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists("history.json"):
            with open("history.json", "r", encoding="utf-8") as f:
                self.history = json.load(f)

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskGeneratorApp(root)
    root.mainloop()