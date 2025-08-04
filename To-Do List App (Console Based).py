tasks = []

def show_menu():
    print("\n1. Add Task\n2. View Tasks\n3. Mark Complete\n4. Delete Task\n5. Save\n6. Exit")

while True:
    show_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append({"task": task, "done": False})
    elif choice == "2":
        for i, t in enumerate(tasks):
            status = "✓" if t["done"] else "✗"
            print(f"{i+1}. {t['task']} [{status}]")
    elif choice == "3":
        index = int(input("Task number to complete: ")) - 1
        tasks[index]["done"] = True
    elif choice == "4":
        index = int(input("Task number to delete: ")) - 1
        tasks.pop(index)
    elif choice == "5":
        with open("tasks.txt", "w") as f:
            for t in tasks:
                f.write(f"{t['task']} - {'Done' if t['done'] else 'Pending'}\n")
        print("Saved to tasks.txt")
    elif choice == "6":
        break
