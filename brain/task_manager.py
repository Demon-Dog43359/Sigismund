from skills.trello import *
from brain.config_loader import load_yaml

def get_incoming_orders_id():
    """Gets the incoming_orders list id that must be used in other functions

    Args:
        N/A

    Returns:
        incoming_orders_id(str): id of the list in a form of string"""

    config = load_yaml("trello.yaml")
    incoming_orders_id = config['boards']['command_deck']['lists']['incoming_orders']['id']
    return incoming_orders_id

def get_archive_id():
    """Gets the archive list id that must be used in other functions

    Args:
        N/A

    Returns:
        archive_id(str): id of the list in form of string"""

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
    """Gets all the tasks in the active orders list and prints them out

    Args:
        N/A

    Returns:
        tasks(list): returns a list of all the cards"""

    tasks = get_cards(get_incoming_orders_id())
    return tasks

def update_task(curr_title, new_title=None, new_description=None):
    """Finds the task based on it's current title, then changes the title and desc, if necessary

    Args:
        curr_title(str): current title of the card to be modified
        new_title(str): new title that user wants the card to have
        new_description(str): new desc that user wants the card to have

    Returns:
        updated_task(dict): updated card in dict format"""

    updated_task = None
    tasks = get_tasks()
    for task in tasks:
        if curr_title.casefold() in task['name'].casefold():
            updated_task = update_card(task['id'], new_title, new_description)
            break
    return updated_task

def archive_task(curr_title):
    """Based on the title of the card, moves it to archive list

    Args:
        curr_title(str): current title of the card to be archived

    Returns:
        archive_task(dict): data of archived card in dict format"""

    archived_task = None
    tasks = get_tasks()
    for task in tasks:
        if task['name'].casefold()==curr_title.casefold():
            archived_task = move_card(task['id'], get_archive_id())
            break
    return archived_task
