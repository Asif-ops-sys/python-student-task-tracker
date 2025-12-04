from task_manager import TaskManager
from task import Task
import random
import json
from datetime import datetime



manager = TaskManager()

manager.filename = "tasks.json"
manager.tasks = []
manager.load_from_file()


while True:
    print("""
===== Student Task Tracker =====
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Exit
""")


    choice = input("Enter choice: ").strip()

    if choice == "1":
        title = input("Enter Title: ")
        desc = input("Enter Description: ")
        manager.add_task(title,desc)
    elif choice == "2":
        manager.view_task()
    elif choice == "3":
        try:
            task_id = int(input("Enter Task ID To Update: "))
            new_title = input("New Title: ")
            new_desc = input("New Description: ")
            manager.update_task(task_id,new_title,new_desc)

        except ValueError:
            print("Please enter a numeric ID!")

    elif choice == "4":
        try:
            task_id = int(input("Enter task ID to delete: "))
            manager.delete_task(task_id)
        except:
            print("Invalid Input!")

    elif choice == "5":
        manager.save_to_file()
        print("Tasks Saved.Goodbye!")
        break
    else:
        print("Invalid Choice!")

