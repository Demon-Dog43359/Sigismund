import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def load_yaml(filename):
    config_path = BASE_DIR / "config" / filename

    with open(config_path, 'r') as file:
        return yaml.safe_load(file)
