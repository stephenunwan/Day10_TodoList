def add_item():
    item = input("\nEnter the task to add\n: ")
    todo_list.append(item)
    for i, action in enumerate(todo_list, start=1):
        todo_dict[i] = action
    print("\n**********TODO LIST*********\n")
    for key,value in todo_dict.items():
        print(f"{key}. {value}")
    print("----------------------------")
    print("\n")

def remove_item():
    if todo_dict:
        print("\n")
        for key,value in todo_dict.items():
            print(f"{key}. {value}")
        while True:
            try:
                item_number = int(input("Enter the number of the task you want to remove: "))
                if item_number in todo_dict:
                    todo_dict.clear()
                    del todo_list[item_number - 1]
                    for i, action in enumerate(todo_list, start=1):
                        todo_dict[i] = action
                    print("\n**********TODO LIST*********\n")
                    for key,value in todo_dict.items():
                        print(f"{key}. {value}")
                    print("----------------------------")
                    print("\n")
                    break
                else:
                    print("Invalid input. Pick a number that's available.")

            except ValueError:
                print("Invalid input. Please choose a number.")

    else:
        print("No tasks in the todo list.")

def view_item():
    if todo_dict:
        print("\n**********TODO LIST*********\n")
        for key,value in todo_dict.items():
            print(f"{key}. {value}")
            print("----------------------------")
        
    else:
        print("No tasks in the todo list.")
    
def exit_program():
    quit()

def play_again():
    while True:
        run_again = input("\nDo you want to perform another operation? (Yes/No): ").strip().lower()
        if run_again == "yes":
            print("Returning to menu...")
            break
        elif run_again == "no":
            print("Bye. Take Care.")
            quit()
        else:
            print("Invalid Input. Please type Yes or No.")

    
todo_dict = {}
todo_list = []
todo_operations = {
    "add_item": add_item, 
    "remove_item": remove_item, 
    "view_item": view_item, 
    "exit_program": exit_program
}

print("Welcome to Your Personal Todo List! What will you like to do?")
while True:
    while True:
        try:
            options = ["Add item", "Remove item", "View item", "Exit"]
            menu_text = "\n".join(f"{i}. {option}" for i, option in enumerate(options, start=1))
            seperator = "----------------------------"
            user_choice = int(input(f"Enter a number.\n{menu_text}\n{seperator}\n: "))
            if user_choice in range(1, len(todo_operations) + 1):
                menu_choice = list(todo_operations.keys())[user_choice - 1]
                todo_operations[menu_choice]()
                break
            else:
                print("Invalid input. Please choose a valid number from the menu.")
        except ValueError:
            print("Invalid input. Please enter a number")

    play_again()


