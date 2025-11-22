import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)

def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)

def add_task(description):
    tasks = load_tasks()
    tasks.append({'description': description, 'completed': False})
    save_tasks(tasks)
    print(f"Added: {description}")

def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for idx, task in enumerate(tasks, 1):
        status = "✅" if task['completed'] else "❌"
        print(f"{idx}. [{status}] {task['description']}")

def complete_task(index):
    tasks = load_tasks()
    try:
        tasks[index - 1]['completed'] = True
        save_tasks(tasks)
        print(f"Marked task {index} as complete.")
    except IndexError:
        print("Invalid task index.")

def delete_task(index):
    tasks = load_tasks()
    try:
        removed = tasks.pop(index - 1)
        save_tasks(tasks)
        print(f"Deleted: {removed['description']}")
    except IndexError:
        print("Invalid task index.")

def show_help():
    print("""
To-Do App Commands:
  add <task description>     Add a new task
  list                      List all tasks
  done <task number>        Mark task as complete
  delete <task number>      Delete a task
  help                      Show this help message
  exit                      Exit the app
""")

def main():
    print("Welcome to the Command-Line To-Do App!")
    show_help()
    while True:
        command = input("\nCommand: ").strip()
        if not command:
            continue
        parts = command.split(' ', 1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ''
        if cmd == 'add' and arg:
            add_task(arg)
        elif cmd == 'list':
            list_tasks()
        elif cmd == 'done' and arg.isdigit():
            complete_task(int(arg))
        elif cmd == 'delete' and arg.isdigit():
            delete_task(int(arg))
        elif cmd == 'help':
            show_help()
        elif cmd == 'exit':
            print("Goodbye!")
            break
        else:
            print("Invalid command. Type 'help' for available commands.")

if __name__ == "__main__":
    main()
