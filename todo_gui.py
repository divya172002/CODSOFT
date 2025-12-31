import tkinter as tk
from tkinter import *
from tkinter import messagebox
import os

class Todolist:
    def __init__(self):
        self.a = Tk()
        self.a.title('TO DO List')
        self.a.geometry('500x500')

        self.tasks = self.load_tasks()
        self.create_widgets()
        self.show_tasks()

        self.a.mainloop()

    def create_widgets(self):
        Label(self.a, text='Write a new Task:', bg='yellow').grid(row=0, column=0, padx=10, pady=5)

        self.e = Entry(self.a, width=30)
        self.e.grid(row=1, column=0, padx=10)

        Button(self.a, text='Add Task', command=self.add_task, bg='yellow').grid(row=1, column=1)

        self.lb = Listbox(self.a, height=10, width=40)
        self.lb.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

        Button(self.a, text='Task Done', command=self.mark_task_done, bg='orange').grid(row=3, column=0)

        Button(self.a, text='Exit', command=self.exit_app, bg='white').grid(row=3, column=1)

    def add_task(self):
        task = self.e.get().strip()
        if task:
            self.tasks.append(task)
            self.lb.insert(tk.END, task)
            self.e.delete(0, tk.END)
            self.save_tasks()
        else:
            messagebox.showwarning("Warning", "Task cannot be empty!")

    def mark_task_done(self):
        if not self.lb.curselection():
            messagebox.showwarning("Warning", "Please select a task")
            return

        index = self.lb.curselection()[0]
        task = self.tasks.pop(index)
        self.lb.delete(index)
        self.save_tasks()
        messagebox.showinfo("Done", f"Task '{task}' marked as done.")

    def save_tasks(self):
        with open("tasks.txt", "w") as f:
            for task in self.tasks:
                f.write(task + "\n")

    def load_tasks(self):
        if os.path.exists("tasks.txt"):
            with open("tasks.txt", "r") as f:
                return f.read().splitlines()
        return []

    def show_tasks(self):
        for task in self.tasks:
            self.lb.insert(tk.END, task)

    def exit_app(self):
        self.save_tasks()
        self.a.destroy()


Todolist()
