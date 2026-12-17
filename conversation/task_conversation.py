from brain.task_manager import create_task, get_tasks, update_task, archive_task
from conversation.task_draft import TaskDraft


def create_task_conversation():
    """starts a conversation to get the task in a string format and creates a task for it in incoming_orders list"""

    task=None
    draft = TaskDraft()
    print('====== CREATE TASK ======')
    draft.title = input('''
Task: \t >''').strip()
    draft.description = input('''
Description: \t >''').strip()
    print('-------------------')
    choice = input(f'''
Title: {draft.title}

Description: {draft.description}

Destination: Incoming Orders

Create this task? (y/n)''').strip()
    if choice=='y':
        task = create_task(draft.title, draft.description)
    return task


def show_tasks_conversation():
    """gets all the tasks as an input and returns them to be printed"""
    print('Fetching tasks...')
    tasks = get_tasks()
    i=1
    print("====== INCOMING ORDERS ======")
    for task in tasks:
        print(f"{i}. {task['name']}")
        i+=1
    return tasks


def update_task_conversation():
    """Starts a conversation for getting the details of updating a task"""
    updated_task=None
    print("====== UPDATE TASK ======")
    current_task = input("""
Current Task Title: \t >""").strip() or None
    new_task_title = input("""
New Task Title: \t >""").strip() or None
    new_task_description = input("""
New Task Description: \t >""").strip() or None
    choice = input(f"""
Current Title: {current_task}

New Task Title: {new_task_title}

New Task Description: {new_task_description}

Proceed (y/n)?""").strip() or None
    if choice=='y':
        updated_task = update_task(current_task, new_task_title, new_task_description)
    return updated_task

def archive_task_conversation():
    """Starts a conversation for getting the task which must be archived"""
    archived_task = None
    print("====== ARCHIVE TASK ======")
    current_task = input("Current Task Title \t >").strip() or None
    choice = input(f"""
Task to be archived: {current_task}

Proceed (y/n)?""").strip()
    if choice=='y':
        archived_task = archive_task(current_task)
    return archived_task

def print_menu():
    print("""
====== SIGISMUND ======
1. Create Task
2. View Tasks
3. Update Task
4. Archive Task
5. Exit

Choice:
    """)


def task_completed():
    input("""
Task Completed.
Press Enter to continue.
""")


if __name__ == "__main__":
    while True:
        print_menu()
        choice = input("> ").strip()
        if choice == '1':
            created_task = create_task_conversation()
            task_completed()
        elif choice == '2':
            tasks = show_tasks_conversation()
            task_completed()
        elif choice == '3':
            updated_task = update_task_conversation()
            task_completed()
        elif choice == '4':
            archived_task = archive_task_conversation()
            task_completed()
        elif choice == '5':
            print('Have a good day!!')
            break
        else:
            print('Invalid Command you dumbfuck, put in a valid number')
