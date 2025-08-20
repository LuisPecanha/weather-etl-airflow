import yaml
from pathlib import Path
from utils.helpers import get_project_root


def load_config(config_name: str) -> dict:
    """
    Load a YAML configuration file from the 'configs' folder in the project root.

    Args:
        config_name (str): Name of the YAML file (e.g. 'openweather.yaml').

    Returns:
        dict: Parsed YAML content as a dictionary.
    
    Raises:
        FileNotFoundError: If the config file does not exist.
        yaml.YAMLError: If the file exists but can't be parsed.
    """
    config_path = get_project_root() / "configs" / config_name

    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    
    with open(config_path, "r") as file:
        return yaml.safe_load(file)