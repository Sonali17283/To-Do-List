import json
import os

# Define the file to store tasks
TASKS_FILE = 'tasks.json'

class Task:
    """
    Represents a single task in the to-do list.
    
    Attributes:
        title (str): The title of the task.
        description (str): A brief description of the task.
        category (str): The category of the task (e.g., Work, Personal).
        completed (bool): The completion status of the task.
    """
    def __init__(self, title, description, category, completed=False):
        """Initializes a new Task.""" [cite: 37]
        self.title = title [cite: 39]
        self.description = description [cite: 40]
        self.category = category [cite: 41]
        self.completed = completed [cite: 42]

    def mark_completed(self):
        """Marks the task as completed.""" [cite: 44]
        self.completed = True [cite: 45]

    def to_dict(self):
        """Converts the Task object to a dictionary for JSON serialization."""
        # This is used for saving the task
        return self.__dict__

    @staticmethod
    def from_dict(data):
        """Creates a Task object from a dictionary (e.g., from JSON)."""
        # This is used for loading the task
        return Task(
            title=data.get('title'),
            description=data.get('description'),
            category=data.get('category'),
            completed=data.get('completed', False)
        )

    def __str__(self):
        """Returns a string representation of the task."""
        status = "Completed" if self.completed else "Pending"
        return f"[{self.category}] {self.title} - {status}\n  Description: {self.description}"

# --- File Handling Functions --- [cite: 46]

def save_tasks(tasks):
    """Saves the list of tasks to the JSON file.""" [cite: 48]
    # Convert list of Task objects to list of dictionaries
    task_dicts = [task.to_dict() for task in tasks]
    with open(TASKS_FILE, 'w') as f: [cite: 49]
        json.dump(task_dicts, f, indent=4) [cite: 50]
    print("Tasks saved successfully.")

def load_tasks():
    """Loads tasks from the JSON file.""" [cite: 51]
    if not os.path.exists(TASKS_FILE):
        return [] [cite: 58]
    
    try:
        with open(TASKS_FILE, 'r') as f: [cite: 55]
            task_data = json.load(f)
            # Convert list of dictionaries back to list of Task objects
            tasks = [Task.from_dict(data) for data in task_data]
            return tasks
    except (json.JSONDecodeError, FileNotFoundError): [cite: 57]
        print("Error reading tasks file or file is empty. Starting with an empty list.")
        return []

# --- User Interaction Functions ---

def display_tasks(tasks):
    """Displays all tasks with their index."""
    if not tasks:
        print("\nNo tasks in your to-do list.")
        return

    print("\n--- Your To-Do List ---")
    for i, task in enumerate(tasks):
        print(f"{i + 1}. {task}")
    print("-------------------------")

def add_task(tasks):
    """Prompts user to add a new task.""" [cite: 78]
    print("\n--- Add a New Task ---")
    title = input("Enter task title: ").strip()
    description = input("Enter task description: ").strip() [cite: 10]
    category = input("Enter category (e.g., Work, Personal, Urgent): ").strip().title() [cite: 13]
    
    if not title:
        print("Task title cannot be empty. Task not added.")
        return

    if not category:
        category = "General" # Default category

    new_task = Task(title=title, description=description, category=category)
    tasks.append(new_task)
    print("Task added successfully.")

def mark_task_completed(tasks):
    """Marks an existing task as completed.""" [cite: 82]
    display_tasks(tasks)
    if not tasks:
        return
        
    try:
        task_num = int(input("Enter the number of the task to mark as completed: "))
        if 1 <= task_num <= len(tasks):
            task = tasks[task_num - 1]
            task.mark_completed()
            print(f"Task '{task.title}' marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """Deletes a task from the list.""" [cite: 84]
    display_tasks(tasks)
    if not tasks:
        return
        
    try:
        task_num = int(input("Enter the number of the task to delete: "))
        if 1 <= task_num <= len(tasks):
            # Remove by index (task_num - 1)
            removed_task = tasks.pop(task_num - 1)
            print(f"Task '{removed_task.title}' deleted successfully.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# --- Main Application Logic --- [cite: 61]

def main():
    """Main function to run the to-do list application."""
    tasks = load_tasks() [cite: 62, 64]
    print("Welcome to your Personal To-Do List Application!")

    while True: [cite: 63]
        print("\n--- Main Menu ---")
        print("1. Add Task") [cite: 65, 66]
        print("2. View Tasks") [cite: 67, 68]
        print("3. Mark Task Completed") [cite: 69, 70]
        print("4. Delete Task") [cite: 71, 72]
        print("5. Exit") [cite: 73, 74]
        
        choice = input("Choose an option (1-5): ") [cite: 75, 76]

        if choice == '1': [cite: 77]
            add_task(tasks)
        
        elif choice == '2': [cite: 79]
            display_tasks(tasks) [cite: 80]
        
        elif choice == '3': [cite: 81]
            mark_task_completed(tasks)
        
        elif choice == '4': [cite: 83]
            delete_task(tasks)
        
        elif choice == '5': [cite: 85]
            save_tasks(tasks) [cite: 86]
            print("Goodbye!")
            break [cite: 86]
        
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main()