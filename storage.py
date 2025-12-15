
import json
import os
from task import Task

class JsonTaskStorage:
    """Handles loading and saving tasks to a JSON file."""

    def __init__(self, filename="tasks.json"):
        """
        Initializes the storage handler.

        Args:
            filename (str): The name of the JSON file to store tasks.
        """
        self.filename = filename

    def load_tasks(self):
        """
        Loads tasks from the JSON file.

        If the file doesn't exist or is empty/corrupt, it returns an empty list.

        Returns:
            list[Task]: A list of Task objects.
        """
        if not os.path.exists(self.filename):
            return []
        
        try:
            with open(self.filename, 'r') as f:
                # Handle empty file case
                content = f.read()
                if not content:
                    return []
                tasks_data = json.loads(content)
            
            # Create Task objects from the loaded data
            tasks = []
            for item in tasks_data:
                task = Task(item['description'])
                task.completed = item['completed']
                tasks.append(task)
            return tasks
        except (json.JSONDecodeError, TypeError, KeyError):
            # If file is corrupt, empty, or has wrong structure, start fresh
            return []

    def save_tasks(self, tasks):
        """
        Saves a list of tasks to the JSON file.

        Args:
            tasks (list[Task]): The list of Task objects to save.
        """
        # Convert Task objects to a list of dictionaries for JSON serialization
        tasks_data = [
            {"description": task.description, "completed": task.completed} 
            for task in tasks
        ]
        with open(self.filename, 'w') as f:
            json.dump(tasks_data, f, indent=4)
