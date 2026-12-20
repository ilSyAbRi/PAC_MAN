from pydantic import BaseModel, ConfigDict, Field, field_validator, StrictInt, ValidationError
import json
from typing import ClassVar
from src.exceptions import ConfigFileError, ConfigFormatError, ConfigValidationError

class LevelConfig(BaseModel):
    model_config = ConfigDict(extra="forbid")

    level: StrictInt = Field(default=1, ge=1)
    width: StrictInt = Field(ge=10)
    height: StrictInt = Field(ge=10)

class Config(BaseModel):
    # model_config = ConfigDict(extra="forbid")
    default_levels: ClassVar = [
        LevelConfig(level=1, width=10, height=10),
        LevelConfig(level=2, width=12, height=12),
        LevelConfig(level=3, width=14, height=14),
        LevelConfig(level=4, width=16, height=16),
        LevelConfig(level=5, width=18, height=18),
        LevelConfig(level=6, width=20, height=20),
        LevelConfig(level=7, width=22, height=22),
        LevelConfig(level=8, width=24, height=24),
        LevelConfig(level=9, width=26, height=26),
        LevelConfig(level=10, width=28, height=28),
    ]


    highscores_file: str
    levels: list[LevelConfig] = Field(default=default_levels, min_length=2)
    lives: StrictInt  = Field(ge=1)
    pacgum_count: StrictInt = Field(ge=1)
    points_per_pacgum: StrictInt = Field(ge=1)
    points_per_super_pacgum: StrictInt = Field(ge=1)
    points_per_ghost: StrictInt = Field(ge=1)
    seed: int
    level_time_limit: StrictInt = Field(ge=1)

    @field_validator("highscores_file")
    @classmethod
    def must_be_json(cls, value):
        if not value.endswith(".json"):
            raise ConfigValidationError("save file must be json")
        return value

    @field_validator("levels")
    @classmethod
    def has_two_levels(cls, value):
        if len(value) < 10:
            raise ValidationError("Must have at least 10 levels")
        return cls.default_levels



def parser_start(cfg_path):
    try:
        with open(cfg_path, mode = "r", encoding="utf-8") as f:
            try:
                config_raw = json.load(f)
            except (json.JSONDecodeError) as e:
                raise ConfigFormatError(f"Invalid json Format: line {e.lineno}")

            try:
                config = Config(**config_raw)
                # for i in config:
                #     print(i)
            except ValidationError as e:
                raise ConfigValidationError(f"Config validation error: {e}")

    except(OSError, UnicodeDecodeError) as e:
        raise ConfigFileError(f"Config file error: {e}")
