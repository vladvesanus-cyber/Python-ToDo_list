import os
import datetime

class ToDo:
    def __init__ (self, task, priority, due_date, created_at, progress):
        self.task = task
        self.priority = priority
        self.due_date = due_date
        self.created_at = created_at
        self.progress = progress

    def __str__(self):
        return f"{self.task} | {self.priority} | {self.due_date} | {self.created_at} | {self.progress}"

completed_tasks = []
incomplete_tasks = []

current_date = datetime.datetime.now().weekday()
if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            print(file.read())
            print("================================")

def mark_complete(completed_task):
    check = False
    with open("tasks.txt", "r") as file:
            while True:
                tasks = file.readline()
                if not tasks:
                    break
                i = tasks.split(" | ")
                if i[0] == completed_task:
                    i[4] = "Complete"
                    completed_tasks.append(i)
                    check = True
                elif i[4] == "Complete\n" or i[4] == "Complete":
                    completed_tasks.append(i)
                else:
                    incomplete_tasks.append(i)
            if not check:
                print("Task not found.")
            with open("tasks.txt", "w") as file:
                completed_tasks_str = ""
                for task in incomplete_tasks:
                    incomplete_task = ToDo(*task)
                    file.write(f"{incomplete_task}")
                for task in completed_tasks:
                    completed_tasks_str += f"{task[0]} | {task[1]} | {task[2]} | {task[3]} | {task[4]}"
                    file.write(f"{completed_tasks_str}")
                    completed_tasks_str = ""

def write_new_task(task):
    incomplete_tasks.append(task.split(" | "))
    with open("tasks.txt", "r") as file:
            while True:
                tasks = file.readline()
                if not tasks:
                    break
                i = tasks.split(" | ")
                if i[4] == "Complete\n" or i[4] == "Complete":
                    completed_tasks.append(i)
                elif i[4] == "Incomleted\n" or i[4] == "Incomleted":
                    incomplete_tasks.append(i)
            
            with open("tasks.txt", "w") as file:
                completed_tasks_str = ""
                file.write("Task | Priority | Due Date | Created At | Progress\n")
                for task in incomplete_tasks:
                    incomplete_task = ToDo(*task)
                    file.write(f"{incomplete_task}\n")
                for task in completed_tasks:
                    completed_tasks_str += f"{task[0]} | {task[1]} | {task[2]} | {task[3]} | {task[4]}"
                    file.write(f"{completed_tasks_str}\n")
                    completed_tasks_str = ""

def check_completed_task():
    current_date = datetime.datetime.now().weekday()
    if current_date == 6:
         with open("tasks.txt", "r") as file:
            while True:
                tasks = file.readline()
                if not tasks:
                    break
                i = tasks.split(" | ")
                if i[4] == "Complete\n" or i[4] == "Complete":
                    completed_tasks.append(i)
                else:
                    incomplete_tasks.append(i)
            incomplete_task = ""
            with open("tasks.txt", "w") as file:
                for task in incomplete_tasks:
                    incomplete_task = ToDo(*task)
                    file.write(f"{incomplete_task}")

def add():
    task = input("Enter a new task: ")
    priority = input("Enter the priority (High, Medium, Low): ")
    due_date = input("Enter the due date (YYYY-MM-DD): ")
    progress = "Incomleted"
    created_at = datetime.datetime.now().strftime("%Y-%m-%d")
    plan = ToDo(task, priority, due_date, created_at, progress)
    write_new_task(plan.__str__())
    print("Task added successfully.")
    completed_tasks.clear()
    incomplete_tasks.clear()

def complete():
    completed_task = input("Enter the task to mark as complete: ")
    mark_complete(completed_task)
    print("task marked as complete.")
    completed_tasks.clear()
    incomplete_tasks.clear()

while True:
    action = input("Choose an action (add, mark as complete(complete), exit): ")
    if action == "add":
        add()

    elif action == "complete":
        complete()
    
    elif action == "exit":
        check_completed_task()
        break
    else:
        print("Invalid action. Please try again.")