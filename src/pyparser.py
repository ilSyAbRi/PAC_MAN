from pydantic import BaseModel, ConfigDict, field_validator, StrictInt, ValidationError
import json
from typing import ClassVar
from src.exceptions import ConfigFileError, ConfigFormatError, ConfigValidationError
import logging

logger = logging.getLogger(__name__)


class LevelConfig(BaseModel):

    MAX_HEIGHT: ClassVar[int] = 60
    MAX_WIDTH: ClassVar[int] = 40

    MIN_HEIGHT: ClassVar[int] = 10
    MIN_WIDTH: ClassVar[int] = 14

    model_config = ConfigDict(extra="allow", frozen=True)

    level: StrictInt = 1
    width: StrictInt = 14
    height: StrictInt = 10

    @field_validator("level", mode="before")
    @classmethod
    def validate_level(cls, value):
        if type(value) is not int or value < 1:
            logger.warning(f"level {value} invalid, applying default")
            return 1
        return value

    @field_validator("width", mode="before")
    @classmethod
    def validate_width(cls, value):
        if type(value) is not int or  value > cls.MAX_WIDTH or value < cls.MIN_WIDTH:
            logger.warning(f"level width {value} invalid, applying default")
            return 14
        return value

    @field_validator("height", mode="before")
    @classmethod
    def validate_height(cls, value):
        if type(value) is not int or value > cls.MAX_HEIGHT or value < cls.MIN_HEIGHT:
            logger.warning(f"level height {value} invalid, applying default")
            return 10
        return value


class Config(BaseModel):
    model_config = ConfigDict(extra="allow", frozen=True)
    default_levels: ClassVar[tuple[LevelConfig, ...]] = (
        LevelConfig(level=1, width=14, height=10),
        LevelConfig(level=2, width=16, height=12),
        LevelConfig(level=3, width=18, height=14),
        LevelConfig(level=4, width=20, height=16),
        LevelConfig(level=5, width=22, height=18),
        LevelConfig(level=6, width=24, height=20),
        LevelConfig(level=7, width=26, height=22),
        LevelConfig(level=8, width=28, height=24),
        LevelConfig(level=9, width=30, height=26),
        LevelConfig(level=10, width=32, height=28),
    )


    highscores_file: str = "highscores.json"
    levels: tuple[LevelConfig, ...] = default_levels
    lives: StrictInt  = 3
    pacgum_count: StrictInt = 42
    points_per_pacgum: StrictInt = 10
    points_per_super_pacgum: StrictInt = 50
    points_per_ghost: StrictInt = 200
    seed: int = 42
    level_time_limit: StrictInt = 90

    @field_validator("highscores_file", mode="before")
    @classmethod
    def validate_highscores_file(cls, value):
        if not isinstance(value, str):
            logger.warning(
                f"highscores_file must be a string, "
                f"got {type(value).__name__}, applying default")
            return "highscores.json"
        if not value.endswith(".json") or value.strip() == ".json":
            logger.warning(
                f"highscores_file must be a json file, "
                f"got {value}, applying default")
            return "highscores.json"
        return value

    @field_validator("levels", mode="before")
    @classmethod
    def validate_levels(cls, value):
        if not isinstance(value, list):
            logger.warning(
                f"levels must be a list, "
                f"got {type(value).__name__}, applying default")
            return cls.default_levels
        if len(value) < 10:
            logger.warning(
                f"invalid number of levels"
                f": {len(value)} < 10 applying default")
            return cls.default_levels

        cleaned = []
        required = ["level", "width", "height"]
        for i, level_obj in enumerate(value):
            if not isinstance(level_obj, dict) or any(param not in level_obj for param in required):
                logger.warning(
                    f"Level {i} ({level_obj}) is not a valid level, applying default")
                cleaned.append(cls.default_levels[min(i, len(cls.default_levels) - 1)])
            else:
                cleaned.append(level_obj)
        return cleaned

    @field_validator("lives", mode="before")
    @classmethod
    def starts_w_three_lives(cls, value):
        if value != 3:
            logger.warning("Player must start "
                        "with 3 lives, applying defaults")
        return 3

    @field_validator("pacgum_count", mode="before")
    @classmethod
    def validate_pacgum_count(cls, value):
        if type(value) is not int or value < 0:
            logger.warning(
                "number of pacgums must be a positive integer, "
                "applying default")
            return 42
        return value

    @field_validator("points_per_pacgum", mode="before")
    @classmethod
    def validate_points_per_pacgum(cls, value):
        if type(value) is not int or value < 0:
            logger.warning("points_per_pacgum must be a positive integer")
            return 10
        return value

    @field_validator("points_per_super_pacgum", mode="before")
    @classmethod
    def validate_points_per_super_pacgum(cls, value):
        if type(value) is not int or value < 0:
            logger.warning("points_per_super_pacgum must be a positive integer")
            return 50
        return value

    @field_validator("points_per_ghost", mode="before")
    @classmethod
    def validate_points_per_ghost(cls, value):
        if type(value) is not int or value < 0:
            logger.warning("points_per_ghost must be a positive integer")
            return 200
        return value

    @field_validator("seed", mode="before")
    @classmethod
    def validate_seed(cls, value):
        if type(value) is not int:
            logger.warning("seed must be an integer, applying default")
            return 42
        return value

    @field_validator("level_time_limit", mode="before")
    @classmethod
    def validate_level_time_limit(cls, value):
        if type(value) is not int:
            logger.warning("level_time_limit must be an integer, applying default")
            return 90
        return value


def parser_start(cfg_path):
    try:
        with open(cfg_path, mode = "r", encoding="utf-8") as f:
            try:
                cleaned = "\n".join(
                    "" if line.lstrip().startswith("#") else line
                    for line in f
                )
                config_raw = json.loads(cleaned)
            except (json.JSONDecodeError) as e:
                raise ConfigFormatError(f"Invalid json Format: line {e.lineno}")
            try:
                if not isinstance(config_raw, dict):
                    logger.warning("Config file must be a dictionary, applying defaults")
                    config = Config()
                else:
                    config = Config(**config_raw)
                    extras = config.__pydantic_extra__ or {}
                    for extra_cfg in extras:
                        logger.warning(f"Unknown key detected and ignored: {extra_cfg}")
            except ValidationError as e:
                raise ConfigValidationError(f"Config validation error: {e}")

    except(OSError, UnicodeDecodeError) as e:
        raise ConfigFileError(f"Config file error: {e}")
    return config
