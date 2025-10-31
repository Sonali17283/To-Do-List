# Project: Personal To-Do List Application

## Objective
[cite_start]This project is a simple command-line Personal To-Do List Application  [cite_start]that allows users to create, view, manage, and delete tasks[cite: 5]. [cite_start]It saves tasks to a local `tasks.json` file so your to-do list persists between sessions[cite: 16].

## Project Structure
## How to Use

1.  **Set Up:**
    * Make sure you have Python 3 installed on your machine[cite: 25].
    * Save the code as `todo.py` inside a folder (e.g., `todo_app`).

2.  **Run the Application:**
    * Open your terminal or command prompt.
    * Navigate to the directory where you saved `todo.py`.
    * Run the script using the following command:
    ```bash
    python todo.py
    ```

3.  **Using the Menu:**
    When you run the application, you will see a main menu with the following options:

    * **1. Add Task:**
        * Prompts you to enter a **title**, **description** [cite: 10], and **category** [cite: 13] for your new task.
        * The title is required. The category defaults to "General" if left blank.

    * **2. View Tasks:**
        * Displays all current tasks in your list.
        * Each task shows its number, category, title, description, and status (Pending/Completed).

    * **3. Mark Task Completed:**
        * Displays all tasks and asks you to enter the number of the task you want to complete[cite: 11].
        * The task's status will be updated to "Completed".

    * **4. Delete Task:**
        * Displays all tasks and asks you to enter the number of the task you want to delete[cite: 11].
        * The task will be permanently removed from the list.

    * **5. Exit:**
        * Saves all your current tasks to the `tasks.json` file[cite: 86].
        * Exits the application.