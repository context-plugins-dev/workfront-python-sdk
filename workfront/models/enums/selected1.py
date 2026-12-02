from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Selected1(str, Enum):
    DEFAULT = "DEFAULT"
    FIELD = "FIELD"

    __str__ = str.__str__


Selected1OrStr: TypeAlias = Annotated[Selected1 | str, open_enum_validator(Selected1)]
