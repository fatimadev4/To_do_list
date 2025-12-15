# To-Do List CLI

A simple, intuitive, and user-friendly command-line application for managing your daily tasks.

## Features

*   **Add Tasks:** Quickly add new tasks to your to-do list.
*   **List Tasks:** View all your current tasks with their completion status.
*   **Mark as Complete:** Mark tasks as complete to track your progress.
*   **Update Tasks:** Edit the description of existing tasks.
*   **Delete Tasks:** Remove tasks you no longer need.
*   **Persistent Storage:** Your tasks are automatically saved to a `tasks.json` file, so you never lose your progress.

## Getting Started

### Prerequisites

*   Python 3.x

### Installation & Running the App

1.  **Clone the repository (or download the files):**
    ```bash
    git clone <your-repository-link>
    cd <repository-directory>
    ```

2.  **Run the application:**
    ```bash
    python main.py
    ```

## Usage

Once the application is running, you will be greeted with a menu. Simply enter the number corresponding to the action you want to perform.

```
--- To-Do List Menu ---
1. Add Task
2. List Tasks
3. Mark Task as Complete
4. Update Task
5. Delete Task
6. Exit
-------------------------
Enter your choice (1-6):
```

Follow the on-screen prompts to manage your tasks. When you exit the application (by choosing option 6), your tasks will be automatically saved.

## Project Structure

The project is organized into the following files:

*   `main.py`: The main entry point for the application. It handles the main loop and user input for the menu.
*   `task.py`: Defines the `Task` class and contains all the functions for task manipulation (adding, listing, updating, etc.).
*   `storage.py`: Manages the loading and saving of tasks to a JSON file (`tasks.json`).
*   `tasks.json`: The file where your tasks are stored. This file is created automatically.
