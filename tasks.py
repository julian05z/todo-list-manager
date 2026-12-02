# Import the needed functions for editing tasks
from display import view_tasks 
from validation import ask_description, ask_deadline, ask_priority, ask_category, get_task_index 

# EXAMPLE OF TASK FORMAT
#
# tasks = [
#     {"description": "Send Application", "notes": "Heading 3", "deadline": "19.05.2026", "priority": "High", "category": "Math", "is_complete": False},
#     {"description": "Send Application", "notes": "", "deadline": "19.05.2026", "priority": "High", "category": "Math", "is_complete": False},
# ]

# Define function for adding tasks to list of tasks

def add_task(task_list, description, deadline, priority, category, notes):
    new_task = {
        "description": description,
        "notes": notes,
        "deadline": deadline,
        "priority": priority,
        "category": category,
        "is_complete": False,
    }
    task_list.append(new_task)


# Define function for editing an existing task

def edit_task(task_list): 
    if len(task_list) == 0: # If there are no tasks, there is nothing to edit
        print("There are no tasks to edit")
        return # leave the function
    
    # View tasks 
    view_tasks(task_list)
    
    # Choose a task
    index = get_task_index(task_list)
    if index is None:
        print("Cancelled.")
        return
    
    # Choose a field
    print("1. Description")
    print("2. Deadline")
    print("3. Priority")
    print("4. Category")
    print("5. Notes")
    print("0. Cancel")
    
    while True:
        field_choice = input("Which field do you want to edit?: ").strip()
    
        if field_choice == "1":
            field = "description"
            break
        elif field_choice == "2":
            field = "deadline"
            break
        elif field_choice == "3":
            field = "priority"
            break
        elif field_choice == "4":
            field = "category"
            break
        elif field_choice == "5":
            field = "notes"
            break
        elif field_choice == "0":
            print("Cancelled.")
            return
        else:
            print("Please choose a valid field.")

    # Edit your field - Check user input with according validation function
    if field ==  "description":
        new_value = ask_description()
    elif field == "deadline":
        new_value = ask_deadline()
    elif field == "priority":
        new_value = ask_priority()
    elif field == "category":
        new_value = ask_category()
    else:
        new_value = input("Enter the new note: ").strip()

    old_value = task_list[index][field]
    task_list[index][field] = new_value
    if new_value == "":
        print("Note removed.")
    else:
        print(f"{field} was changed from {old_value} to {new_value}.")
    view_tasks(task_list)


# Define function for setting task status to complete

def complete_task(task_list, index):
    task_list[index]['is_complete'] = True


# Define function for removing tasks from the list - return removed_task for message in main.py

def remove_task(task_list, index):
    removed_task = task_list.pop(index)
    return removed_task