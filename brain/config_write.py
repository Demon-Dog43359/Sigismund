import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def save_yaml(data, filename):
    config_path = BASE_DIR / 'config' / filename

    with open(config_path, 'w') as file:
        yaml.dump(data, file, sort_keys=False, default_flow_style=False) #sort_keys=False prevents keys from getting sorted in an order I did not want them to get sorted in and default_flow_style keeps readable blocks
        print('Data Dump successfull')


if __name__ == "__main__":
    config = {
        "test":"Sigismund Write test"
    }

    save_yaml(config, "test.yaml")
