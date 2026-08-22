from pathlib import Path

import yaml


def load_config(config_path: str = "config/config.yaml") -> dict:
    path = Path(config_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parent.parent / path
    with path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)
