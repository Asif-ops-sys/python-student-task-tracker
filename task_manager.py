from datetime import datetime
import random
import json
from task import Task


class TaskManager:
    tasks = []
    def add_task(self,title,description):

        title = input("Enter the task title: ")
        description = input("Enter task description: ")
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        id = random.randint(1,201)
        new_task = Task(title,description,time,id)
        TaskManager.tasks.append(new_task)
        print("Task Added Succesfully!")
    
    
    def view_task(self):

        if TaskManager.tasks == []:
            print("No tasks available")
            return

        for details in TaskManager.tasks:
            print (f"ID: {details.id} \nTITLE: {details.title} \nDESCRIPTION: {details.description} \nCREATED: {details.created_at}")


    def update_task(self):
        if TaskManager.tasks == []:
            print("No tasks available")
            return

        for details in TaskManager.tasks:
            print (f"ID: {details.id} \nTITLE: {details.title} \nDESCRIPTION: {details.description} \nCREATED: {details.created_at}")

        task_id = int(input("Enter The ID: "))

        found = False
        for task in TaskManager.tasks:
            if task.id == task_id:
                found = True

        

                new_title = input("Enter new title        :")
                new_desc = input("Enter new description       :")

                if new_title != "":
                    task.title = new_title
                if new_desc != "":
                    task.description = new_desc
                print("Task Updated Successfully!")
                break

                
        if not found:
            print("Task Not Found!")



    def delete_task(self,task_id):
        if TaskManager.tasks == []:
            print("No tasks available")
            return

        for details in TaskManager.tasks:
            print (f"ID: {details.id} \nTITLE: {details.title} \nDESCRIPTION: {details.description} \nCREATED: {details.created_at}")


        found = False

        for task in TaskManager.tasks:
            if task.id == task_id:
                found = True
                TaskManager.tasks.remove(task)
                print("Task Deleted Succesfully!")
                break
        if not found:
            print("Task Not Found!")


        
    def save_to_file(self):
        if TaskManager.tasks == []:
            print("No tasks to save!")

        data = []

        for t in TaskManager.tasks:
            data.append({
                "id": t.id,
                "title": t.title,
                "description": t.description,
                "created_at": t.created_at
            })

        try:
            with open(self.filename,"w") as f:
                json.dump(data, f, indent=4)
        except:
            print("Error Saving File!")


            
    def load_from_file(self):
        try:
            with open (self.filename,"r") as f:
                data = json.load(f)
                for i in data:
                    task = Task(
                        i["title"],
                        i["description"],
                        i["created_at"],
                        i["id"]
                        )
                    self.tasks.append(task)
        except FileNotFoundError:
            pass
        except json.JSONDecodeError:
            pass

