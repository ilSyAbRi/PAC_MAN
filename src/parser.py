from dataclasses import dataclass
from src.exceptions import ConfigFileError, ConfigFormatError, ConfigValidationError
import json

@dataclass
class Config:
    highscores_file: str
    levels: list
    level_dimensions: list[dict]
    lives: int
    pacgum_count: int
    points_per_pacgum: int
    points_per_super_pacgum: int
    points_per_ghost: int
    seed: int
    level_time_limit: int

    def __post_init__(self):
        if not isinstance(self.highscores_file, str):
            raise ValueError("highscores_file has to be a string")
        if not self.highscores_file.endswith(".json"):
            raise ValueError("highscores_file has to be a json file")
        if not isinstance(self.levels, list):
            raise ValueError("levels have to be a list")


def parser_start(cfg_path):
    try:
        with open(cfg_path, mode = "r", encoding="utf-8") as fp:
            try:
                config_raw = json.load(fp)
            except (json.JSONDecodeError) as e:
                raise ConfigFormatError(f"Invalid Json Format: {e.lineno}")

            try:
                config = Config(**config_raw)
            except TypeError as e:
                raise ConfigValidationError(f"Unknown config parameter: {e}")
            except ValueError as e:
                raise ConfigValidationError(f"Invalid Value: {e}")
    except(OSError, UnicodeDecodeError) as e:
        raise ConfigFileError(f"Config file error: {e}")
