import json
import os
from pathlib import Path


def load_config(config_path: str = None) -> dict:
    if config_path is None:
        config_path = Path(__file__).parent / "config.json"
    
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"No existe archivo de configuración: {config_path}")
    
    with open(config_path, "r") as f:
        return json.load(f)


def get_db_config(config_path: str = None) -> dict:
    config = load_config(config_path)
    return config.get("database", {})


def validate_db_config(config: dict) -> bool:
    required_keys = ["host", "port", "user", "database"]
    for key in required_keys:
        if key not in config:
            raise ValueError(f"Falta la clave de configuración: {key}")
    return True
