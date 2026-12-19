from dataclasses import dataclass
from src.exceptions import ConfigFileError, ConfigFormatError, ConfigValidationError
import json


@dataclass
class Config:
    highscores_file: str
    levels: list[dict]
    lives: int
    pacgum_count: int
    points_per_pacgum: int
    points_per_super_pacgum: int
    points_per_ghost: int
    seed: int
    level_time_limit: int

    def __post_init__(self):
        expected_lvl_data= ["level", "width", "height"]

        if not isinstance(self.highscores_file, str):
            raise ConfigFormatError("highscores_file has to be a string")
        if not self.highscores_file.endswith(".json"):
            raise ConfigFormatError("highscores_file has to be a json file")

        if not isinstance(self.levels, list):
            raise ConfigFormatError("levels has to be a list")
        for level in self.levels:
            if type(level) is not dict:
                raise ConfigFormatError("level data has to be in a dict")
        for level_dct in self.levels:
            for datapoint in expected_lvl_data:
                if datapoint not in level_dct.keys():
                    raise ConfigFormatError(
                        "level has to "
                        f"include a {datapoint} key for each level")
            for value in level_dct.values():
                if type(value) is not int or value < 1:
                    raise ConfigValidationError(
                        "levels: values have to be an integer > 0")


        if type(self.lives) is not int or self.lives < 1:
            raise ConfigValidationError("Number of lives has to be an int > 0")
        if type(self.pacgum_count) is not int or self.pacgum_count < 1:
            raise ConfigValidationError("Number of pacgums has to be an int > 0")
        if type(self.points_per_pacgum) is not int or self.points_per_pacgum < 1:
            raise ConfigValidationError("Points per pacgum has to be an int > 0")
        if type(self.points_per_ghost) is not int or self.points_per_ghost < 1:
            raise ConfigValidationError("points per ghost has to be an int > 0")
        if type(self.seed) is not int or self.seed < 1:
            raise ConfigValidationError("seed number has to be an int > 0")
        if type(self.level_time_limit) is not int or self.level_time_limit < 1:
            raise ConfigValidationError("level time limit has to be an int > 0")


def parser_start(cfg_path):
    try:
        with open(cfg_path, mode = "r", encoding="utf-8") as fp:
            try:
                config_raw = json.load(fp)
            except (json.JSONDecodeError) as e:
                raise ConfigFormatError(f"Invalid Json Format: line {e.lineno}")

            try:
                config = Config(**config_raw)
            except TypeError as e:
                raise ConfigValidationError(f"Unknown config parameter: {e}")
            except (ConfigValidationError, ValueError) as e:
                raise ConfigValidationError(f"Invalid Value: {e}")
    except(OSError, UnicodeDecodeError) as e:
        raise ConfigFileError(f"Config file error: {e}")
