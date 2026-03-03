tasks = []
print("=== welcome to my todo list  ===")

def show_menu():
    print("\n=== Menu ===")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"Task added: {task}")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\n=== Your Tasks ===")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def remove_task():
    view_tasks()
    if tasks:
        try:
            task_index = int(input("Enter the task number to remove: ")) - 1
            if 0 <= task_index < len(tasks):
                removed_task = tasks.pop(task_index)
                print(f"Task removed: {removed_task}")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

while True:
    show_menu()
    choice = input("Choose an option (1-4): ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Exiting the app. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
