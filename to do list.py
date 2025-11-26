tasks = []

def show_menu():
    print("\n==== TASK MANAGER ====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Edit Task")
    print("4. Remove Task")
    print("5. Exit")

def view_tasks():
    if not tasks:
        print("\nNo tasks found.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter new task: ")
    tasks.append(task)
    print("Task added successfully.")

def edit_task():
    view_tasks()
    if tasks:
        try:
            task_no = int(input("\nEnter task number to edit: "))
            if 1 <= task_no <= len(tasks):
                new_task = input("Enter the updated task: ")
                tasks[task_no - 1] = new_task
                print("Task updated successfully.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def remove_task():
    view_tasks()
    if tasks:
        try:
            task_no = int(input("\nEnter task number to remove: "))
            if 1 <= task_no <= len(tasks):
                removed = tasks.pop(task_no - 1)
                print(f"Task '{removed}' removed successfully.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

while True:
    show_menu()
    choice = input("Choose an option: ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        edit_task()
    elif choice == "4":
        remove_task()
    elif choice == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")