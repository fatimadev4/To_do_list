
import os

# --- Task Class Definition ---
class Task:
    def __init__(self, description):
        if not isinstance(description, str) or not description.strip():
            raise ValueError("Task description cannot be empty.")
        self.description = description.strip()
        self.completed = False

    def __repr__(self):
        status = "✅" if self.completed else "🔲"
        return f"{status} {self.description}"

# --- Functions ---

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_menu():
    """Prints the main menu options."""
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Mark Task as Complete")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    print("-------------------------")

def add_task(tasks):
    """Prompts user for a task and adds it to the provided list."""
    clear_screen()
    print("--- Add a New Task ---")
    description = input("Enter the task title: ")
    try:
        new_task = Task(description)
        tasks.append(new_task)
        print(f"\n✅ Task '{new_task.description}' added successfully!")
    except ValueError as e:
        print(f"\n❌ Error: {e}")
    input("\nPress Enter to return to the menu...")

def list_tasks(tasks):
    """Displays all tasks from the provided list."""
    clear_screen()
    print("--- Your Tasks ---")
    if not tasks:
        print("No tasks yet. Add one to get started!")
    else:
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")
    input("\nPress Enter to return to the menu...")

def print_task_list_for_selection(tasks):
    """Prints a list of tasks for selection without a pause."""
    print("--- Current Tasks ---")
    if not tasks:
        print("No tasks available.")
        return False
    else:
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}")
        print("-----------------------")
        return True

def get_task_index(tasks, prompt):
    """Helper function to get a valid task index from the user."""
    try:
        choice = int(input(prompt))
        if 1 <= choice <= len(tasks):
            return choice - 1
        else:
            print("\n❌ Invalid task number. Please try again.")
            return None
    except ValueError:
        print("\n❌ Invalid input. Please enter a number.")
        return None

def mark_task_complete(tasks):
    """Marks a selected task as complete in the provided list."""
    clear_screen()
    print("--- Mark Task as Complete ---")
    if print_task_list_for_selection(tasks):
        index = get_task_index(tasks, "Enter the number of the task to mark as complete: ")
        
        if index is not None:
            if tasks[index].completed:
                print(f"\nℹ️ Task '{tasks[index].description}' was already complete.")
            else:
                tasks[index].completed = True
                print(f"\n✅ Marked '{tasks[index].description}' as complete.")
    input("\nPress Enter to return to the menu...")

def update_task(tasks):
    """Updates the description of a selected task in the provided list."""
    clear_screen()
    print("--- Update a Task ---")
    if print_task_list_for_selection(tasks):
        index = get_task_index(tasks, "Enter the number of the task to update: ")
        
        if index is not None:
            new_description = input(f"Enter the new description for '{tasks[index].description}': ")
            try:
                Task(new_description) 
                tasks[index].description = new_description
                print("\n✅ Task updated successfully!")
            except ValueError as e:
                print(f"\n❌ Error: {e}")
    input("\nPress Enter to return to the menu...")

def delete_task(tasks):
    """Deletes a selected task from the provided list."""
    clear_screen()
    print("--- Delete a Task ---")
    if print_task_list_for_selection(tasks):
        index = get_task_index(tasks, "Enter the number of the task to delete: ")
        
        if index is not None:
            confirm = input(f"Are you sure you want to delete '{tasks[index].description}'? (y/n): ").lower()
            if confirm == 'y':
                removed_task = tasks.pop(index)
                print(f"\n✅ Task '{removed_task.description}' has been deleted.")
            else:
                print("\nℹ️ Deletion cancelled.")
    input("\nPress Enter to return to the menu...")

