todo_list = []

while True:
    print("___ Welcome to our to-do app ___")
    print("___ to-do list manager ___")
    print("1. Add task")
    print("2. View all task")
    print("3. View completed task")
    print("4. View incomplete task")
    print("5. Mark task as complete")
    print("6. Exit")

    choice = int(input("Enter your choice(1/4):> "))

    if choice == 1:
        task_name = input("Enter the task name:> ")
        todo_list.append({"name": task_name, "completed": False})
        print("Task Added!")
    elif choice == 2:
        if not todo_list:
            print("To-do list is empty")
        else:
            for idx, task in enumerate(todo_list, 1):
                status = "✓" if task["completed"] else ""
                print(f"{idx}. {status} {task["name"]}")
    elif choice == 3:
        for idx, task in enumerate(todo_list, 1):
            completed = True if task["completed"] else False
            if completed:
                print(f"{idx}. ✓ {task["name"]}")
    elif choice == 4:
        completed = True if task["completed"] else False
        if not completed:
            print(f"{idx}. {task["name"]}")
    elif choice == 5:
        if not todo_list:
            print("Empty to-do list!")
        else:
            task_num = int(input("Enter your task number:> "))
            if 1 <= task_num <= len(todo_list):
                todo_list[task_num - 1]["completed"] = True
                print("Task as completed")
    elif choice == 6:
        print("Good Bye")
        break
    else:
        print("Invalid choice number. please try again!")
