"""Read config.txt and turn it into a validated dictionary.

Usage:
    from parse.parse_and_validate import parse_config

    config = parse_config("config.txt")
    config["WIDTH"]   # 20
    config["ENTRY"]   # (0, 0)

Any problem raises a ConfigError with a message ready to print.
"""

from typing import Any, Literal, Optional

from pydantic import (BaseModel, ConfigDict, Field, ValidationError,
                      field_validator, model_validator)

from utils.errors import ConfigError

MAX_SIZE = 100


class MazeConfig(BaseModel):
    """The rules every value of config.txt must follow."""

    # extra="forbid": an unknown key (a typo like WITDH) is an error.
    model_config = ConfigDict(extra="forbid")

    WIDTH: int = Field(ge=1, le=MAX_SIZE)
    HEIGHT: int = Field(ge=1, le=MAX_SIZE)
    ENTRY: tuple[int, int]
    EXIT: tuple[int, int]
    OUTPUT_FILE: str = Field(min_length=1)
    PERFECT: bool
    SEED: Optional[int] = Field(default=None, ge=0, le=1000000)
    ALGORITHM: Literal['dfs', 'prim'] = 'dfs'

    @field_validator("ENTRY", "EXIT", mode="before")
    @classmethod
    def split_coordinates(cls, value: Any) -> Any:
        """Turn the text "x,y" into a list [x, y] before the type check."""
        if isinstance(value, str):
            parts = value.split(",")
            if len(parts) != 2:
                raise ValueError("must be written x,y (for example 0,0)")
            return [part.strip() for part in parts]
        return value

    @field_validator("PERFECT", mode="before")
    @classmethod
    def only_true_or_false(cls, value: Any) -> Any:
        """Accept only True or False (pydantic alone also takes yes, 1...)."""
        if isinstance(value, str) and value.lower() not in ("true", "false"):
            raise ValueError("must be True or False")
        return value

    @model_validator(mode="after")
    def check_entry_and_exit(self) -> "MazeConfig":
        """Check what needs several values: entry and exit vs the size."""
        for name, (x, y) in (("ENTRY", self.ENTRY), ("EXIT", self.EXIT)):
            if not (0 <= x < self.WIDTH and 0 <= y < self.HEIGHT):
                raise ValueError(f"{name} ({x},{y}) is outside the maze "
                                 f"({self.WIDTH}x{self.HEIGHT})")
        if self.ENTRY == self.EXIT:
            raise ValueError("ENTRY and EXIT must be different")
        return self


def read_pairs(path: str) -> dict[str, str]:
    """Read the KEY=VALUE lines of the file, as text.

    Empty lines and lines starting with # are ignored.

    Raises:
        ConfigError: if the file cannot be read or a line is malformed.
    """
    try:
        with open(path, encoding="utf-8") as file:
            lines = file.read().splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise ConfigError(f"cannot read '{path}': {error}") from error

    pairs: dict[str, str] = {}
    for number, line in enumerate(lines, start=1):
        line = line.strip()
        if line == "" or line.startswith("#"):
            continue
        if "=" not in line:
            raise ConfigError(f"line {number}: expected KEY=VALUE, "
                              f"got '{line}'")
        key, value = line.split("=", 1)
        key = key.strip()
        if key in pairs:
            raise ConfigError(f"line {number}: '{key}' is given twice")
        pairs[key] = value.strip()
    return pairs


def parse_config(path: str) -> dict[str, Any]:
    """Read and validate the configuration file.

    Returns:
        A dictionary with the keys WIDTH, HEIGHT, ENTRY, EXIT,
        OUTPUT_FILE, PERFECT and SEED (None when not given).
        ENTRY and EXIT are (x, y) tuples.

    Raises:
        ConfigError: with every problem found, one per line.
    """
    pairs = read_pairs(path)
    try:
        config = MazeConfig.model_validate(pairs)
    except ValidationError as error:
        problems = []
        for problem in error.errors():
            message = problem["msg"].removeprefix("Value error, ")
            if problem["loc"]:
                message = f"{problem['loc'][0]}: {message}"
            problems.append(message)
        raise ConfigError("\n".join(problems)) from None
    result: dict[str, Any] = config.model_dump()
    return result
