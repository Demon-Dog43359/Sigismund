import os 
import requests
from dotenv import load_dotenv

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
    boards = get_boards()

    for board in boards:
        print(board['name'], '-', board['id'])

    board_id = input("Enter the board ID to check for: ")

    lists = get_lists(board_id)

    for trello_list in lists:
        print(trello_list['name'])
