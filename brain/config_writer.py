import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def save_yaml(data, filename):
    config_path = BASE_DIR / 'config' / filename

    if not config_path.exists():
        raise FileNotFoundError(f"{config_path} does not exist")

    with open(config_path, 'w') as file:
        yaml.safe_dump(data, file, sort_keys=False, default_flow_style=False) #sort_keys=False prevents keys from getting sorted in an order I did not want them to get sorted in and default_flow_style keeps readable blocks
        return True

if __name__ == "__main__":
    config = {
        "project":"Sigismund",
        "status":"testing",
        "version":2
    }

    save_yaml(config, "test.yaml")
