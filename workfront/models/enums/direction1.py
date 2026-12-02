from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Direction1(str, Enum):
    """Sort direction (asc or desc). Defaults to asc if omitted."""

    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


Direction1OrStr: TypeAlias = Annotated[Direction1 | str, open_enum_validator(Direction1)]
