import os
import datetime

class ToDo:
    def __init__ (self, task, field, priority, due_date, created_at, progress):
        self.task = task
        self.field = field
        self.priority = priority
        self.due_date = due_date
        self.created_at = created_at
        self.progress = progress

    def __str__(self):
        return f"{self.task} | {self.field} | {self.priority} | {self.due_date} | {self.created_at} | {self.progress}"

def sort(task):
     return datetime.datetime.strptime(task.due_date, "%d/%m/%Y")

completed_tasks = []
in_progress_tasks = []
not_started_tasks = []

if os.path.exists("tasks.txt") and os.path.getsize("tasks.txt") != 0:
        with open("tasks.txt", "r") as file:
            next(file)
            for line in file:
               data = line.strip().split(" | ")
               object = ToDo(data[0], data[1], data[2], data[3], data[4], data[5])
               if object.progress == "Completed":
                    completed_tasks.append(object)
               elif object.progress == "Not started":
                    not_started_tasks.append(object)
               elif object.progress == "In progress":
                    in_progress_tasks.append(object)

def add_task():
     task = input("Add new task: ")
     field = input("Which field does this belong to")
     priority = input("Set up the priority: ")
     due_date = input("Set up due date:")
     created_time = datetime.datetime.now().strftime("%d/%m/%Y")
     state = "Not started"
     line = ToDo(task,field, priority, due_date, created_time, state)
     not_started_tasks.append(line)

def mark_as():
     found = False
     task = input("Which task you want to mark: ")
     prev_mark = input("Which mark do this task has: ")
     mark = input("How do you want to mark(In progress, Completed): ")
     source = []
     if prev_mark == "Not started":
          source = not_started_tasks

     elif prev_mark == "In progress":
          source = in_progress_tasks

     else:
          print("Wrong initial mark input.")
          return

     for i, elements in enumerate(source):
          if elements.task == task:
               data = source.pop(i)
               found = True
               break

     if not found:
          print("Task is not found.")
          return
     
     if mark == "In progress":
          source = in_progress_tasks
     
     elif mark == "Completed":
          source = completed_tasks
     
     else:
          print("Wrong new mark input.")
          return

     source.append(data)

def save_in_file():
     current_date = datetime.datetime.now().weekday()
     if current_date == 6:
          data = not_started_tasks + in_progress_tasks
     else:
          data = not_started_tasks + in_progress_tasks + completed_tasks
     data.sort(key = sort)
     with open("tasks.txt", "w") as file:
          file.write("Task | Field | Priority | Due Date | Created At | Progress\n")
          for task in data:
               file.write(str(task) + "\n")

while True:
     command = input("Choose your act(add, change, exit)")
     if command == "add":
          add_task()
          save_in_file()
     elif command == "change":
          mark_as()
          save_in_file()
     elif command == "exit":
          not_started_tasks.clear()
          in_progress_tasks.clear()
          completed_tasks.clear()
          break
     else:
          print("Invalid command. Try again.")