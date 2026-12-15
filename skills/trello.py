import os
import requests
from dotenv import load_dotenv
from brain.config_loader import load_yaml
from brain.config_writer import save_yaml


load_dotenv()

api_key = os.getenv("TRELLO_API_KEY")
api_token = os.getenv("TRELLO_API_TOKEN")

BASE_URL = "https://api.trello.com/1"

def get_boards():
	"""Fetch all boards for authenticated user from Trello API
	
	Returns:
		list or dict: parsed JSON response from Trello database
	"""
	
	url = f"{BASE_URL}/members/me/boards"

	params = {
		"key":api_key,
		"token":api_token
	}
	
	response = requests.get(url, params=params)
    
	response.raise_for_status()
    
	return response.json()


def get_lists(board_id):
	"""Fetch all lists from a particular board
	
	Args:
		board_id(str): Unique ID of trello board
	Returns:
		list or dict: parsed JSON response of all lists belonging to a particular board_Id.
	"""
	
	
	url = f"{BASE_URL}/boards/{board_id}/lists"

	params = {
		'key':api_key,
		'token':api_token
	}
	
	response = requests.get(url, params=params)
	
	response.raise_for_status()

	return response.json()

def get_cards(list_id):
    """Takes the list_id as the input and returns all the cards sitting inside the current list

    Args:
        list_id(str): Cards will be taken from this list

    Returns:
        list: Parse JSON response containing cards"""

    url = f"{BASE_URL}/lists/{list_id}/cards"
    params = {
        'key':api_key,
        'token':api_token
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def get_card(card_id):
    """Takes the card_id as an argument and returns the JSON object containing all the data related to the card.

    Args:
        card_id(str): Card Id to be searched for

    Returns:
        dict: card details"""

    url = f"{BASE_URL}/cards/{card_id}"
    params = {
        'key':api_key,
        'token':api_token
    }

    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()
def sync_trello_state():
    """Compares the fetched boards & lists to existing ones, then updates if necessary"""
    config = load_yaml("trello.yaml")
    boards = get_boards()
    for board in boards:
        if board["name"]==config["boards"]["command_deck"]["name"]:
            if config['boards']['command_deck']['id'] is None:
                config["boards"]["command_deck"]["id"] = board["id"]

    command_deck_id = config['boards']['command_deck']['id']
    trello_lists = get_lists(command_deck_id)
    configured_lists = config['boards']['command_deck']['lists']

    for trello_list in trello_lists:
        for key, configured_list in configured_lists.items():
            if trello_list['name'] == configured_list['name']:
                if configured_list['id'] is None:
                    configured_list['id'] = trello_list['id']

    save_yaml(config, "trello.yaml")



def create_card(list_id, name, description=""):
    """Creates a card based on the list id and name provided, description should remain empty for now

    Args:
        list_id(str): Trello List ID where the card will be inserted
        name(str): Card title
        description(str): optional description for each card

    Returns:
        dict: created card data """

    url = f"{BASE_URL}/cards"
    params = {
        "key":api_key,
        "token": api_token,
        "idList": list_id,
        "name": name,
        "desc": description
    }

    response = requests.post(url, params=params)
    response.raise_for_status()
    return response.json()

def move_card(card_id, destination_list_id):
    """Moves an already existing card to a different list, based on the ids given.

    Args:
        card_id(str): ID of the card to be moved
        destination_list_id(str): ID of the destination list

    Returns:
        dict: updated card data"""

    url = f"{BASE_URL}/cards/{card_id}"
    params = {
        "key":api_key,
        "token":api_token,
        "idList":destination_list_id
    }

    response = requests.put(url, params=params)
    response.raise_for_status()
    return response.json()

def update_card(card_id, name=None, description=None):
    """Takes the card_id, optional name and optional description that needs to be updated or changed in a card

    Args:
        card_id(str): Card ID of the card to be updated
        name(str): New title that must be put on the card
        description(str): New description of the card

    Returns:
        dict: updated card information"""

    url = f"{BASE_URL}/cards/{card_id}"

    params = {
        "key":api_key,
        "token":api_token,
    }

    if name is not None:
        params['name'] = name
    if description is not None:
        params['desc'] = description

    response = requests.put(url, params=params)
    response.raise_for_status()
    return response.json()
if __name__ == "__main__":
    config = load_yaml("trello.yaml")
    incoming_orders_id = config['boards']['command_deck']['lists']['incoming_orders']['id']
    cards = get_cards(incoming_orders_id)

    print("===Cards in Incoming Orders===")
    for card in cards:
        print(card['name'], '-', card['id'])

    update_card('6b1fbd2e666e6c9f80afbdfa', 'Card Update test', 'Updated desc')
