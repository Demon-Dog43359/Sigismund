# This file is there to load all the configuration files that have been created. It gives an identity.

import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def load_config():
    config_path = BASE_DIR / "config" / "sigismund.yaml"

    with open(config_path, "r") as file:   # we use with block so that we do not have to remember to close the file, it automatically closes when the block is exited
        return yaml.safe_load(file)     # sale_load() returns the config file as a python dictionary

if __name__ == "__main__":
    config = load_config()
    print(config)    
