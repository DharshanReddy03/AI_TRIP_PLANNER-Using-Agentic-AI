from pathlib import Path

import yaml


def load_config(config_path: str = "config/config.yaml") -> dict:
    path = Path(config_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parent.parent / path
    with path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)
import yaml
import os

def load_config(config_path: str = "config/config.yaml") -> dict:
    with open(config_path, "r") as file:
        config = yaml.safe_load(file)
        # print(config)
    return config