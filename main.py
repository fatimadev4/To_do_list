
# --- Main Application Runner ---
from storage import JsonTaskStorage
import task

def main():
    """Main function to run the to-do application."""
    # Initialize storage and load tasks
    storage = JsonTaskStorage()
    tasks = storage.load_tasks()
    print(f"✅ Loaded {len(tasks)} task(s) from {storage.filename}.")
    input("Press Enter to continue...")

    while True:
        task.clear_screen()
        task.display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            task.add_task(tasks)
        elif choice == '2':
            task.list_tasks(tasks)
        elif choice == '3':
            task.mark_task_complete(tasks)
        elif choice == '4':
            task.update_task(tasks)
        elif choice == '5':
            task.delete_task(tasks)
        elif choice == '6':
            # Save tasks before exiting
            storage.save_tasks(tasks)
            print(f"\n✅ Saved {len(tasks)} task(s). Goodbye!")
            break
        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 6.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()
