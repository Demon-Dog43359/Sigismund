from brain.task_manager import create_task
from conversation.task_draft import TaskDraft
def start_task_conversation():
    """Asks the user to input the task in a string format and creates a task for it in incoming_orders list"""

    task=None
    draft = TaskDraft()
    draft.title = input('Task: ')
    draft.description = input('Description: ')
    print("create the task below?")
    print(draft.show())
    choice = input('y/n?')
    if choice=='y':
        task = create_task(draft.title, draft.description)
    return task
if __name__ == "__main__":
    new_task = start_task_conversation()
    if new_task is not None:
        print('Task created')
    else:
        print('Task not created')
