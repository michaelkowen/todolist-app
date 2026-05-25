#This is a new version (4.0) of the to-do list program
#Version history:
#Version 1: Script (no functions)
#Version 2: Refactored with functions
#Version 3: Includes .txt file handing
#Version 4: Upgraded data structure to dictionary (from list) and works with .json file format
#Version 5: Upgraded to have a due date variable




import os
import json


####File operations####

def save_tasks(task_list):
    try:
        with open("tasks.json","w") as file:
            json.dump(task_list, file, indent=4)

            print(">> Tasks saved to 'tasks.json'")
    except Exception as e:
        print(f">> Error saving file: {e}")


def load_tasks():
    try:
        with open("tasks.json","r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(">> No file found. Starting a new list.")
        return[]


####Workers####




def add_task(task_list):
    name = input("Please enter your new task:")
    new_task = {"title": name, "completed": False, "date":"no date"}
    task_list.append(new_task)
    print(f"'{new_task['title']}' has now been added to your to-do list.")



def view_tasks(task_list):
    if not task_list:
        print("Your list is empty!")
    else:
         print("Here are you tasks:")
         for i, v, in enumerate(task_list):
            if v["completed"] == True:
                status = "[x]"
            else:
                status = "[ ]"   

            print(f"{i}. {status} {v['title']} Due:{v['date']}")
    
    print("-------------------------------")


def complete_task(task_list):
        if not task_list:
          print("Your list is empty.")
        else:
            while True:
                print("\nCurrent tasks:")
                for i, v, in enumerate(task_list):
                    if v["completed"] == True:
                        status = "[x]"
                    else:
                        status = "[ ]"   
                    print(f"{i}. {status} {v['title']}")
                print("-------------------------------")

                user_input = input("Please enter the index number of the task you want to mark as done (or type 'back' to cancel):")

                if user_input.lower() == "back":
                    break #return to main menu

                else:
                    try:
                        index_to_remove = int(user_input)
                        
                        if index_to_remove < 0:
                            print(">> Error: Negative numbers not not allowed.")
                            continue 
                            
                        else:
                            task_list[index_to_remove]['completed'] = True
                            removed_item = task_list[index_to_remove]['title']
                            print(f"Success! '{removed_item}' has now been marked as done.")
                            break
                    except ValueError:
                        print(">>Error: Please enter a valid index.")
                    except IndexError:
                        print(">>Error: That index number does not exist.")



def date_task(task_list):
        if not task_list:
          print("Your list is empty.")
        else:
            while True:
                print("\nCurrent tasks:")
                for i, v, in enumerate(task_list):
                    if v["completed"] == True:
                        status = "[x]"
                    else:
                        status = "[ ]"   
                    print(f"{i}. {status} {v['title']} Due:{v['date']}")
                print("-------------------------------")

                user_input = input("Please enter the index number of the task for which you would like to add a due date (or type 'back' to cancel):")

                if user_input.lower() == "back":
                    break #return to main menu

                else:
                    try:
                        index_to_date = int(user_input)
                        
                        if index_to_date < 0:
                            print(">> Error: Negative numbers not not allowed.")
                            continue 
                            
                        else:
                            date_to_add = input("Please enter the due date (format: MM/DD/YEAR)")
                            task_list[index_to_date]['date'] = date_to_add
                            dated_item = task_list[index_to_date]['title']
                            print(f"Success! '{dated_item}'  is now due on {date_to_add}.")
                            break
                    except ValueError:
                        print(">>Error: Please enter a valid index.")
                    except IndexError:
                        print(">>Error: That index number does not exist.")



def remove_task(task_list):
    if not task_list:
          print("Your list is empty.")
    else:
        while True:
                print("\nCurrent tasks:")
                for i, v, in enumerate(task_list):
                    if v["completed"] == True:
                        status = "[x]"
                    else:
                        status = "[ ]"   
                    print(f"{i}. {status} {v['title']}")
                print("-------------------------------")
            
                user_input = input("Please enter the index number of the task you'd like to remove (or type 'back' to cancel):")

                if user_input.lower() == "back":
                    break #return to main menu

                else:
                    try:
                        index_to_remove = int(user_input)
                        
                        if index_to_remove < 0:
                            print(">> Error: Negative numbers not not allwed.")
                            continue 
                            
                        else:
                            removed_item = task_list.pop(index_to_remove)
                            print(f"Success! '{removed_item['title']}' has now been removed from your to-do list.")
                            break
                    except ValueError:
                        print(">>Error: Please enter a valid index.")
                    except IndexError:
                        print(">>Error: That index number does not exist.")

  

#### Manager ####

#load tasks from tasks.json
my_tasks = load_tasks()
actions = ['add','view','remove', 'complete', 'date', 'quit']

print("Welcome to to-do list 5.0.")

while True: 
    print("\nActions: " + ", ".join(actions))
    action = input("Please enter the action you wish to take: ").strip().lower()

    if action == "quit": 
        save_tasks(my_tasks)
        print("good-bye!")
        break 
    elif action == "view":
        view_tasks(my_tasks)
    elif action == "add":
        add_task(my_tasks)
    elif action == "complete":
        complete_task(my_tasks)
    elif action == "remove":
        remove_task(my_tasks)
    elif action == "date":
        date_task(my_tasks)
    else:
        print(f"Invalid action. Options: {actions}")
        
    





    