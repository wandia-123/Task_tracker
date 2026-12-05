import json
def display_menu():
    print("\n=========================")
    print(        " DAILY TASK TRACKER")
    print("===========================")
    print("1. Add a new task")
    print("2. view all tasks")
    print("3. Mark task as completed")
    print("4. Delete a task")
    print("5. Exit")
    print("=================")

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4) 

def load_tasks():
    try:
        with open("tasks.json", "r")as file:
            return json.load(file)
    except FileNotFoundError:
        return[]               

def get_task_number():
    try:
        number = int(input("Enter task number:"))
        return number
    except ValueError:
        print("Please enter a valid number")
        return None

def main():
    print("Welcome to Daily Task Tracker!")

    tasks = load_tasks()
    

    while True:
        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            task = input("Enter your task:")
            tasks.append({"name": task, "completed": False})
            print("Task added successfully.")

        elif choice == "2":
            if len(tasks) == 0:
                print("No tasks have been added yet.")
            else:
                print("\n===========YOUR TASKS==========")
                for number, task in enumerate(tasks, start=1):
                    status = "Completed" if task["completed"]else "Pending"
                    print(f"{number}. {task['name']} - {status}")
               
           
        elif choice == "3":
            if len(tasks) == 0:
                print("No tasks available to complete.")
            else:
                print("\nYOUR TASKS:")

                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task['name']}")

                task_number = get_task_number()
                if task_number is None:
                    continue

                if 1 <= task_number <= len(tasks):
                    tasks[task_number - 1]["completed"] = True
                    save_task(tasks)
                    print("Task marked as completed")
                else:
                    print("Invalid task number")    

               

        elif choice == "4":
            if len(tasks) == 0:
                print("There are no tasks to delete.")
            else:
                print("\nYOURS TASKS:")

                for numbe, task in enumerate(tasks, start=1):
                    print(f"{number}. {task['name']}")

                task_number = get_task_number()

                if task_number is None:
                    continue

                if 1 <= task_number <= len(tasks):
                    deleted_task = tasks.pop(task_number - 1)
                    save_tasks(tasks)
                    print(f"{deleted_task['name']} deleted successfully!")
                else:
                    print("Invalid task number.")

        elif choice == "5":
            print("Thank you for using Daily Task Tracker!")
            break                       
            
        else:
            print("Invalid choice please try again.")
main()            
        
          