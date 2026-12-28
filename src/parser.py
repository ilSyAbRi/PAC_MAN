"""Configuration parser and validation models."""

from pydantic import (
    BaseModel,
    ConfigDict,
    field_validator,
)
import json
from typing import Any, ClassVar
import logging

logger = logging.getLogger(__name__)


class LevelConfig(BaseModel):
    """Configuration for a single game level."""

    MAX_HEIGHT: ClassVar[int] = 40
    MAX_WIDTH: ClassVar[int] = 60

    MIN_HEIGHT: ClassVar[int] = 10
    MIN_WIDTH: ClassVar[int] = 14

    MIN_LEVEL: ClassVar[int] = 1
    MAX_LEVEL: ClassVar[int] = 100

    model_config = ConfigDict(extra="allow", frozen=True)

    level: int = 1
    width: int = 14
    height: int = 10

    @field_validator("level", mode="before")
    @classmethod
    def validate_level(cls, value: Any) -> int:
        """Validate level number."""
        if (
            type(value) is not int
            or value < cls.MIN_LEVEL
            or value > cls.MAX_LEVEL
        ):
            logger.warning(f"single level {value} invalid, applying default")
            return cls.MIN_LEVEL
        return int(value)

    @field_validator("width", mode="before")
    @classmethod
    def validate_width(cls, value: Any) -> int:
        """Validate level width."""
        if (
            type(value) is not int
            or value > cls.MAX_WIDTH
            or value < cls.MIN_WIDTH
        ):
            logger.warning(f"level width {value} invalid, applying default")
            return cls.MIN_WIDTH
        return int(value)

    @field_validator("height", mode="before")
    @classmethod
    def validate_height(cls, value: Any) -> int:
        """Validate level height."""
        if (
            type(value) is not int
            or value > cls.MAX_HEIGHT
            or value < cls.MIN_HEIGHT
        ):
            logger.warning(f"level height {value} invalid, applying default")
            return cls.MIN_HEIGHT
        return int(value)


class Config(BaseModel):
    """Main game configuration."""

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

    MIN_N_LEVELS: ClassVar[int] = len(default_levels)
    MAX_N_LEVELS: ClassVar[int] = LevelConfig.MAX_LEVEL

    DEFAULT_LIVES: ClassVar[int] = 3

    DEFAULT_PACGUM_COUNT: ClassVar[int] = 42
    MIN_PACGUM_COUNT: ClassVar[int] = 1
    MAX_PACGUM_COUNT: ClassVar[int] = (
        LevelConfig.MAX_WIDTH * LevelConfig.MAX_HEIGHT
    )

    DEFAULT_POINTS_PER_PACGUM: ClassVar[int] = 10
    MIN_POINTS_PER_PACGUM: ClassVar[int] = 1
    MAX_POINTS_PER_PACGUM: ClassVar[int] = 10000

    DEFAULT_POINTS_PER_SUPER_PACGUM: ClassVar[int] = 50
    MIN_POINTS_PER_SUPER_PACGUM: ClassVar[int] = 1
    MAX_POINTS_PER_SUPER_PACGUM: ClassVar[int] = 10000

    DEFAULT_POINTS_PER_GHOST: ClassVar[int] = 200
    MIN_POINTS_PER_GHOST: ClassVar[int] = 1
    MAX_POINTS_PER_GHOST: ClassVar[int] = 10000

    DEFAULT_SEED: ClassVar[int] = 42
    MIN_SEED: ClassVar[int] = 1
    MAX_SEED: ClassVar[int] = 2**32 - 1

    DEFAULT_LEVEL_TIME_LIMIT: ClassVar[int] = 90
    MIN_TIME_LIMIT: ClassVar[int] = 1
    MAX_TIME_LIMIT: ClassVar[int] = 3600

    highscores_file: str = "highscores.json"
    levels: tuple[LevelConfig, ...] = default_levels
    lives: int = 3
    pacgum_count: int = 42
    points_per_pacgum: int = 10
    points_per_super_pacgum: int = 50
    points_per_ghost: int = 200
    seed: int = 42
    level_time_limit: int = 90


    @classmethod
    def parse_file(cls, cfg_path: str) -> "Config":
        """Load and validate configuration from a JSON file."""
        try:
            with open(cfg_path, mode="r", encoding="utf-8") as f:
                try:
                    cleaned = "\n".join(
                        "" if line.lstrip().startswith("#") else line
                        for line in f
                    )
                    config_raw = json.loads(cleaned)
                except (json.JSONDecodeError) as e:
                    logger.warning(f"Invalid json Format:"
                                f" line {e.lineno}, applying defaults")
                    config = cls()
                    return config
                if not isinstance(config_raw, dict):
                    logger.warning(
                        "Config file must be a dictionary, applying defaults"
                    )
                    config = cls()
                else:
                    config = cls(**config_raw)

                    extras = config.__pydantic_extra__ or {}
                    for extra_cfg in extras:
                        logger.warning(
                            f"Unknown key detected and ignored: {extra_cfg}"
                        )
                    model_keys = set(cls.model_fields.keys())
                    config_keys = set(config_raw.keys())
                    for missing in model_keys - config_keys:
                        logger.warning(
                            f"Missing key in config file: {missing},"
                            " applying default")
        except (OSError, UnicodeDecodeError) as e:
            logger.warning(f"Config file error: {e}, applying defaults")
            return cls()
        return config


    @field_validator("highscores_file", mode="before")
    @classmethod
    def validate_highscores_file(cls, value: Any) -> str:
        """Validate highscores JSON filename."""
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
    def validate_levels(
        cls, value: Any
    ) -> tuple[LevelConfig, ...] | list[LevelConfig | dict[str, Any]]:
        """Validate and sanitize the levels list."""
        if not isinstance(value, list):
            logger.warning(
                f"levels must be a list, "
                f"got {type(value).__name__}, applying default")
            return cls.default_levels
        if (
            len(value) < cls.MIN_N_LEVELS
            or len(value) > cls.MAX_N_LEVELS
        ):
            logger.warning(
                f"levels must have between {len(cls.default_levels)} "
                f"and {LevelConfig.MAX_LEVEL} levels, "
                f"got {len(value)}, applying default")
            return cls.default_levels

        cleaned: list[LevelConfig | dict[str, Any]] = []
        required = ["level", "width", "height"]
        for i, level_obj in enumerate(value):
            if (
                not isinstance(level_obj, dict)
                or any(param not in level_obj for param in required)
            ):
                logger.warning(
                    f"Level {i+1} ({level_obj}) is not a valid level, "
                    "applying default")
                default_idx = min(i, len(cls.default_levels) - 1)
                cleaned.append(cls.default_levels[default_idx])
            else:
                cleaned.append(level_obj)
        return cleaned

    @field_validator("lives", mode="before")
    @classmethod
    def starts_w_three_lives(cls, value: Any) -> int:
        """Enforce starting with 3 lives."""
        if value != cls.DEFAULT_LIVES:
            logger.warning(
                "Player must start with 3 lives, applying defaults"
            )
        return cls.DEFAULT_LIVES

    @field_validator("pacgum_count", mode="before")
    @classmethod
    def validate_pacgum_count(cls, value: Any) -> int:
        """Validate pacgum count."""
        if (
            type(value) is not int
            or value < cls.MIN_PACGUM_COUNT
            or value > cls.MAX_PACGUM_COUNT
        ):
            logger.warning(
                "number of pacgums invalid, "
                "applying default")
            return cls.DEFAULT_PACGUM_COUNT
        return int(value)

    @field_validator("points_per_pacgum", mode="before")
    @classmethod
    def validate_points_per_pacgum(cls, value: Any) -> int:
        """Validate points per pacgum."""
        if (
            type(value) is not int
            or value < cls.MIN_POINTS_PER_PACGUM
            or value > cls.MAX_POINTS_PER_PACGUM
        ):
            logger.warning("points_per_pacgum invalid, applying default")
            return cls.DEFAULT_POINTS_PER_PACGUM
        return int(value)

    @field_validator("points_per_super_pacgum", mode="before")
    @classmethod
    def validate_points_per_super_pacgum(cls, value: Any) -> int:
        """Validate points per super pacgum."""
        if (
            type(value) is not int
            or value < cls.MIN_POINTS_PER_SUPER_PACGUM
            or value > cls.MAX_POINTS_PER_SUPER_PACGUM
        ):
            logger.warning("points_per_super_pacgum invalid, applying default")
            return cls.DEFAULT_POINTS_PER_SUPER_PACGUM
        return int(value)

    @field_validator("points_per_ghost", mode="before")
    @classmethod
    def validate_points_per_ghost(cls, value: Any) -> int:
        """Validate points per ghost."""
        if (
            type(value) is not int
            or value < cls.MIN_POINTS_PER_GHOST
            or value > cls.MAX_POINTS_PER_GHOST
        ):
            logger.warning("points_per_ghost invalid, applying default")
            return cls.DEFAULT_POINTS_PER_GHOST
        return int(value)

    @field_validator("seed", mode="before")
    @classmethod
    def validate_seed(cls, value: Any) -> int:
        """Validate random seed."""
        if (
            type(value) is not int
            or value < cls.MIN_SEED
            or value > cls.MAX_SEED
        ):
            logger.warning("seed must be an integer, applying default")
            return cls.DEFAULT_SEED
        return int(value)

    @field_validator("level_time_limit", mode="before")
    @classmethod
    def validate_level_time_limit(cls, value: Any) -> int:
        """Validate level time limit in seconds."""
        if (
            type(value) is not int
            or value < cls.MIN_TIME_LIMIT
            or value > cls.MAX_TIME_LIMIT
        ):
            logger.warning(
                "level_time_limit must be an integer between 1 and 3600, "
                "applying default"
            )
            return cls.DEFAULT_LEVEL_TIME_LIMIT
        return int(value)


def parser_start(cfg_path: str) -> Config:
    """Load and validate configuration from a JSON file."""
    try:
        with open(cfg_path, mode="r", encoding="utf-8") as f:
            try:
                cleaned = "\n".join(
                    "" if line.lstrip().startswith("#") else line
                    for line in f
                )
                config_raw = json.loads(cleaned)
            except (json.JSONDecodeError) as e:
                logger.warning(f"Invalid json Format:"
                               f" line {e.lineno}, applying defaults")
                config = Config()
                return config
            if not isinstance(config_raw, dict):
                logger.warning(
                    "Config file must be a dictionary, applying defaults"
                )
                config = Config()
            else:
                config = Config(**config_raw)

                extras = config.__pydantic_extra__ or {}
                for extra_cfg in extras:
                    logger.warning(
                        f"Unknown key detected and ignored: {extra_cfg}"
                    )
                model_keys = set(Config.model_fields.keys())
                config_keys = set(config_raw.keys())
                for missing in model_keys - config_keys:
                    logger.warning(
                        f"Missing key in config file: {missing},"
                        " applying default")
    except (OSError, UnicodeDecodeError) as e:
        logger.warning(f"Config file error: {e}, applying defaults")
        config = Config()
        return config
    return config
