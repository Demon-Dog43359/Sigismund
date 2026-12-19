from skills.trello import *
from brain.config_loader import load_yaml

def get_incoming_orders_id():
    """gets the incoming_orders list id that must be used in other functions"""

    config = load_yaml("trello.yaml")
    incoming_orders_id = config['boards']['command_deck']['lists']['incoming_orders']['id']
    return incoming_orders_id

def get_archive_id():
    """gets the archive list id that must be used in other functions"""

    config = load_yaml('trello.yaml')
    archive_id = config['boards']['command_deck']['lists']['archive']['id']
    return archive_id

def create_task(title, description=None):
    """Creates a new sigismund task, all new tasks go to Incoming Orders for now

    Args:
        title(str): Title of the task
        description: Information about the task

    Returns:
        dict: created card from the task"""


    card = create_card(get_incoming_orders_id(), title, description)
    return card

def get_tasks():
    """gets all the tasks in the active orders list and prints them out"""

    tasks = get_cards(get_incoming_orders_id())
    return tasks

def update_task(curr_title, new_title=None, new_description=None):
    """finds the task based on it's current title, then changes the title and desc, if necessary"""

    updated_task = None
    tasks = get_tasks()
    for task in tasks:
        if curr_title.casefold() in task['name'].casefold():
            updated_task = update_card(task['id'], new_title, new_description)
            break
    return updated_task

def archive_task(curr_title):
    """based on the title of the card, moves it to archive list"""

    archived_task = None
    tasks = get_tasks()
    for task in tasks:
        if task['name'].casefold()==curr_title.casefold():
            archived_task = move_card(task['id'], get_archive_id())
            break
    return archived_task

if __name__ == "__main__":
    archived_task = archive_task('testing task creation')
    print("task archived: ", archived_task['name'])
