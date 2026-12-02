from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Direction2(str, Enum):
    """Sort direction for the grouped values (asc or desc). Defaults to asc if omitted."""

    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


Direction2OrStr: TypeAlias = Annotated[Direction2 | str, open_enum_validator(Direction2)]
