from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type1(str, Enum):
    """Type of the subject"""

    USER = "USER"
    GROUP = "GROUP"
    TEAM = "TEAM"
    ROLE = "ROLE"
    COMPANY = "COMPANY"

    __str__ = str.__str__


Type1OrStr: TypeAlias = Annotated[Type1 | str, open_enum_validator(Type1)]
