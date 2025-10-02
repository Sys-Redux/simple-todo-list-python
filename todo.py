todo_list = []

while True:
    try:
        print("\n~~~~~ TODO LIST ~~~~~")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")

        choose = int(input("Choose an option (1-4): "))

        # User must select valid option
        if 0 <= choose <= 4:

            # Add Task
            if choose == 1:
                task = input("Enter a new task: ")
                todo_list.append(task)
                print(f'Task "{task}" added.')

            # View Tasks
            elif choose == 2:
                if not todo_list:
                    print("You have no tasks in your TODO list.")
                else:
                    print("\nYour Tasks:")
                    for idx, task in enumerate(todo_list, start=1):
                        print(f"{idx}. {task}")

            # Delete Task
            elif choose == 3:
                if not todo_list:
                    print("You have no tasks to delete.")
                else:
                    print("\nYour Tasks:")
                    for idx, task in enumerate(todo_list, start=1):
                        print(f"{idx}. {task}")
                    try:
                        task_num = int(input("Enter the task number to delete: "))
                        if 1 <= task_num <= len(todo_list):
                            removed_task = todo_list.pop(task_num - 1)
                            print(f'Task "{removed_task}" deleted.')
                        else:
                            print("Invalid task number.")
                    except ValueError:
                        print("Please enter a valid number.")

            # Exit
            elif choose == 4:
                print("Exiting the TODO list application. Goodbye!")
                break
        else:
            print("Please choose a valid option between 1 and 4.")
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 4.")