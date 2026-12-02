from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeFormat1(str, Enum):
    H12 = "h12"
    H24 = "h24"

    __str__ = str.__str__


TimeFormat1OrStr: TypeAlias = Annotated[TimeFormat1 | str, open_enum_validator(TimeFormat1)]
