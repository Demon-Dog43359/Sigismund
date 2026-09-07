# This file is there to load all the configuration files that have been created. It gives an identity.

import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def load_yaml(filename):
    config_path = BASE_DIR / "config" / filename
    
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)


if __name__ == "__main__":
    sigismund = load_yaml("sigismund.yaml")
    trello = load_yaml('trello.yaml')
    print(trello['boards'].keys())    
