import json
import os
import hashlib
import uuid
from datetime import datetime

# ============================================================================
# FILE STORAGE CONFIGURATION
# ============================================================================
USERS_FILE = 'users.json'
TASKS_FILE = 'tasks.json'

# Global variable to track current logged-in user
current_user = None

# ============================================================================
# STEP 1: USER AUTHENTICATION - PASSWORD HASHING
# ============================================================================

def hash_password(password):
    """Hash password using SHA-256 for security"""
    return hashlib.sha256(password.encode()).hexdigest()

# ============================================================================
# FILE HANDLING - LOAD AND SAVE USERS
# ============================================================================

def load_users():
    """Load all registered users from file"""
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, 'r') as file:
                return json.load(file)
        except Exception as e:
            print("Error loading users: " + str(e))
            return {}
    return {}

def save_users(users):
    """Save users to file"""
    try:
        with open(USERS_FILE, 'w') as file:
            json.dump(users, file, indent=4)
    except Exception as e:
        print("Error saving users: " + str(e))

# ============================================================================
# FILE HANDLING - LOAD AND SAVE TASKS
# ============================================================================

def load_tasks():
    """Load all tasks from file"""
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, 'r') as file:
                return json.load(file)
        except Exception as e:
            print("Error loading tasks: " + str(e))
            return {}
    return {}

def save_tasks(tasks):
    """Save tasks to file"""
    try:
        with open(TASKS_FILE, 'w') as file:
            json.dump(tasks, file, indent=4)
    except Exception as e:
        print("Error saving tasks: " + str(e))

# ============================================================================
# USER AUTHENTICATION - REGISTRATION
# ============================================================================
# Requirement: Create a function to prompt the user to enter a username 
# and password
# Requirement: Ensure that the username is unique
# Requirement: Hash the password for security before storing it in a file
# ============================================================================

def register():
    """
    REQUIREMENT 1 - REGISTRATION FUNCTION
    - Prompts user to enter username and password
    - Ensures username is unique
    - Hashes password for security
    - Stores in file
    """
    print("\n" + "=" * 60)
    print("REGISTRATION")
    print("=" * 60)
    
    users = load_users()
    
    #Prompt for username
    while True:
        username = input("Enter a username: ").strip()
        
        #Ensure username is unique
        if username in users:
            print("Username already exists. Please choose another username.")
            continue
        
        if not username:
            print("Username cannot be empty.")
            continue
        
        if len(username) < 3:
            print("Username must be at least 3 characters long.")
            continue
        
        break
    
    #Prompt for password
    while True:
        password = input("Enter a password: ").strip()
        
        if not password:
            print("Password cannot be empty.")
            continue
        
        if len(password) < 6:
            print("Password must be at least 6 characters long.")
            continue
        
        confirm_password = input("Confirm your password: ").strip()
        
        if password != confirm_password:
            print("Passwords do not match. Please try again.")
            continue
        
        break
    
    #Hash the password for security
    hashed_password = hash_password(password)
    
    users[username] = {
        'password': hashed_password,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    save_users(users)
    print("\nRegistration successful, " + username + "!\n")

# ============================================================================
# USER AUTHENTICATION - LOGIN
# ============================================================================
# Requirement: Create a function to prompt the user for their username and
# password
# Requirement: Validate the credentials by comparing them with the stored data
# Requirement: Grant access to the task manager upon successful login
# ============================================================================

def login():
    """
    REQUIREMENT 1 - LOGIN FUNCTION
    - Prompts user for username and password
    - Validates credentials by comparing with stored data
    - Grants access upon successful login
    """
    print("\n" + "=" * 60)
    print("LOGIN")
    print("=" * 60)
    
    global current_user
    users = load_users()
    
    if not users:
        print("No registered users found. Please register first.\n")
        return None
    
    username = input("Enter your username: ").strip()
    
    if username not in users:
        print("Username not found.\n")
        return None
    
    password = input("Enter your password: ").strip()
    
    hashed_password = hash_password(password)
    
    if users[username]['password'] == hashed_password:
        current_user = username
        print("\nLogin successful! Welcome, " + username + "!\n")
        return username
    else:
        print("Invalid password.\n")
        return None

# ============================================================================
# ADD A TASK
# ============================================================================
# Requirement: Create a function that prompts the user for a task description
# Requirement: Assign a unique task ID
# Requirement: Set the status to Pending
# Requirement: Store the task in a file
# Requirement: Confirm that the task was added
# ============================================================================

def add_task():
    """
    REQUIREMENT 2 - ADD A TASK FUNCTION
    - Prompts user for task description
    - Assigns unique task ID
    - Sets status to Pending
    - Stores in file
    - Confirms task was added
    """
    print("\n" + "=" * 60)
    print("ADD A TASK")
    print("=" * 60)
    
    if not current_user:
        print("You must be logged in to add a task.\n")
        return
    
    while True:
        description = input("Enter task description: ").strip()
        if description:
            break
        else:
            print("Task description cannot be empty.")
    
    tasks = load_tasks()
    
    if current_user not in tasks:
        tasks[current_user] = []
    
    #Assign a unique task ID
    task_id = str(uuid.uuid4())[:8]
    
    #Set status to Pending
    task = {
        'id': task_id,
        'description': description,
        'status': 'Pending',
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    
    #Store task in file
    tasks[current_user].append(task)
    save_tasks(tasks)
    
    #Confirm that task was added
    print("\nTask added successfully!")
    print("Task ID: " + task_id)
    print("Description: " + description)
    print("Status: Pending\n")

# ============================================================================
# VIEW TASKS
# ============================================================================
# Requirement: Create a function to retrieve and display all tasks for the 
# logged-in user
# Requirement: Each task should show the task ID, description, and status
# (Pending or Completed)
# ============================================================================

def view_tasks():
    """
    REQUIREMENT 3 - VIEW TASKS FUNCTION
    - Retrieves and displays all tasks for logged-in user
    - Shows task ID, description, and status (Pending or Completed)
    """
    print("\n" + "=" * 60)
    print("VIEW TASKS")
    print("=" * 60)
    
    if not current_user:
        print("You must be logged in to view tasks.\n")
        return
    
    #Retrieve all tasks for logged-in user
    tasks = load_tasks()
    user_tasks = tasks.get(current_user, [])
    
    if not user_tasks:
        print("\nYou have no tasks.\n")
        return
    
    print("\nTasks for " + current_user + ":\n")
    
    #Display task ID, description, and status
    print("Task ID" + " " * 5 + "Description" + " " * 24 + "Status")
    print("-" * 60)
    
    for task in user_tasks:
        if all(key in task for key in ['id', 'description', 'status']):
            task_id = str(task['id']).ljust(12)
            description = str(task['description']).ljust(35)
            status = str(task['status']).ljust(12)
            print(task_id + description + status)
        else:
            print("Skipping invalid task entry")
    
    print("-" * 60)
    print("Total tasks: " + str(len(user_tasks)) + "\n")

# ============================================================================
# MARK A TASK AS COMPLETED
# ============================================================================
# Requirement: Create a function that allows the user to select a task by 
# its ID and update its status to Completed
# ============================================================================

def mark_task_completed():
    """
    REQUIREMENT 4 - MARK TASK AS COMPLETED FUNCTION
    - Allows user to select task by ID
    - Updates status to Completed
    """
    print("\n" + "=" * 60)
    print("MARK A TASK AS COMPLETED")
    print("=" * 60)
    
    if not current_user:
        print("You must be logged in to mark tasks.\n")
        return
    
    tasks = load_tasks()
    user_tasks = tasks.get(current_user, [])
    
    if not user_tasks:
        print("You have no tasks to mark as completed.\n")
        return
    
    # Display all tasks
    print("\nYour tasks:\n")
    print("#" + " " * 2 + "Task ID" + " " * 5 + "Description" + " " * 24 + "Status")
    print("-" * 63)
    
    for i, task in enumerate(user_tasks, 1):
        number = str(i).ljust(3)
        task_id = str(task['id']).ljust(12)
        description = str(task['description']).ljust(35)
        status = str(task['status']).ljust(12)
        print(number + task_id + description + status)
    
    #Allow user to select task by ID
    while True:
        task_id = input("\nEnter the Task ID to mark as completed: ").strip()
        
        if not task_id:
            print("Task ID cannot be empty.")
            continue
        
        # Find task by ID
        task_found = False
        for task in user_tasks:
            if task['id'] == task_id:
                if task['status'] == 'Completed':
                    print("This task is already marked as completed.\n")
                else:
                    task['status'] = 'Completed'
                    task['completed_at'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    save_tasks(tasks)
                    print("\nTask marked as completed!")
                    print("Task ID: " + task_id)
                    print("Description: " + task['description'])
                    print("Status: Completed\n")
                task_found = True
                break
        
        if not task_found:
            print("Task with ID '" + task_id + "' not found. Please try again.")
            continue
        
        break

# ============================================================================
# DELETE A TASK
# ============================================================================
# Requirement: Create a function that allows the user to select a task by 
# its ID and delete it from their task list
# ============================================================================

def delete_task():
    """
    REQUIREMENT 5 - DELETE A TASK FUNCTION
    - Allows user to select task by ID
    - Deletes from task list
    """
    print("\n" + "=" * 60)
    print("DELETE A TASK")
    print("=" * 60)
    
    if not current_user:
        print("You must be logged in to delete tasks.\n")
        return
    
    tasks = load_tasks()
    user_tasks = tasks.get(current_user, [])
    
    if not user_tasks:
        print("You have no tasks to delete.\n")
        return
    
    # Display all tasks
    print("\nYour tasks:\n")
    print("#" + " " * 2 + "Task ID" + " " * 5 + "Description" + " " * 24 + "Status")
    print("-" * 63)
    
    for i, task in enumerate(user_tasks, 1):
        number = str(i).ljust(3)
        task_id = str(task['id']).ljust(12)
        description = str(task['description']).ljust(35)
        status = str(task['status']).ljust(12)
        print(number + task_id + description + status)
    
    while True:
        task_id = input("\nEnter the Task ID to delete: ").strip()
        
        if not task_id:
            print("Task ID cannot be empty.")
            continue
        
        task_found = False
        for i, task in enumerate(user_tasks):
            if task['id'] == task_id:
                #Delete from task list
                deleted_task = user_tasks.pop(i)
                save_tasks(tasks)
                print("\nTask deleted successfully!")
                print("Task ID: " + deleted_task['id'])
                print("Description: " + deleted_task['description'] + "\n")
                task_found = True
                break
        
        if not task_found:
            print("Task with ID '" + task_id + "' not found. Please try again.")
            continue
        
        break

# ============================================================================
# CREATE INTERACTIVE MENU
# ============================================================================
# Requirement: Build a menu that allows users to choose between:
# - Add a Task
# - View Tasks
# - Mark a Task as Completed
# - Delete a Task
# - Logout
# Requirement: For each option, call the corresponding function
# ============================================================================

def display_task_menu():
    """
    REQUIREMENT 6 - DISPLAY TASK MANAGEMENT MENU
    - Shows menu options for logged-in user
    - Options: Add Task, View Tasks, Mark as Completed, Delete Task, Logout
    """
    print("\n" + "=" * 60)
    print("TASK MANAGER - " + current_user)
    print("=" * 60)
    print("1. Add a Task")
    print("2. View Tasks")
    print("3. Mark a Task as Completed")
    print("4. Delete a Task")
    print("5. Logout")
    print("=" * 60)

def display_auth_menu():
    """Display authentication menu for not logged-in users"""
    print("\n" + "=" * 60)
    print("TASK MANAGER - MAIN MENU")
    print("=" * 60)
    print("1. Register")
    print("2. Login")
    print("3. Exit")
    print("=" * 60)

def main():
    """
    MAIN FUNCTION
    - Loops through menus
    - Handles user authentication
    - Manages task operations
    - Continues looping until user exits or logs out
    """
    print("\n" + "=" * 60)
    print("WELCOME TO TASK MANAGER")
    print("=" * 60)
    
    global current_user
    
    while True:
        if current_user:
            display_task_menu()
            choice = input("Enter your choice (1-5): ").strip()
            
            if choice == '1':
                add_task()
            elif choice == '2':
                view_tasks()
            elif choice == '3':
                mark_task_completed()
            elif choice == '4':
                delete_task()
            elif choice == '5':
                print("\n" + "=" * 60)
                print("Logging out " + current_user + "...")
                print("=" * 60)
                current_user = None
                print("You have been logged out successfully.\n")
            else:
                print("Invalid choice. Please enter a number between 1 and 5.\n")
        
        else:
            # User is not logged in
            display_auth_menu()
            choice = input("Enter your choice (1-3): ").strip()
            
            if choice == '1':
                register()
            elif choice == '2':
                login()
            elif choice == '3':
                print("\n" + "=" * 60)
                print("Thank you for using Task Manager!")
                print("=" * 60 + "\n")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 3.\n")

if __name__ == "__main__":
    main()