import os 
import requests
from dotenv import load_dotenv
from brain.config_loader import load_yaml



load_dotenv()

api_key = os.getenv("TRELLO_API_KEY")
api_token = os.getenv("TRELLO_API_TOKEN")

BASE_URL = "https://api.trello.com/1"

def get_boards():
    url = f"{BASE_URL}/members/me/boards"

    params = {
        "key":api_key,
        "token":api_token
    }

    response = requests.get(url, params=params)
    
    response.raise_for_status()
    
    return response.json()


def get_lists(board_id):
    url = f"{BASE_URL}/boards/{board_id}/lists"

    params = {
        'key':api_key,
        'token':api_token
    }

    response = requests.get(url, params=params)

    response.raise_for_status()

    return response.json()

if __name__ == "__main__":

    trello = load_yaml('trello.yaml')
    board_id = trello['boards']['command_deck']['id']    
    
    lists = get_lists(board_id)

    for trello_list in lists:
        print(trello_list['name'], '-', trello_list['id'])
