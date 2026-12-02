from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Role1(str, Enum):
    """Role to assign to the subject"""

    VIEWER = "viewer"
    EDITOR = "editor"
    MANAGER = "manager"

    __str__ = str.__str__


Role1OrStr: TypeAlias = Annotated[Role1 | str, open_enum_validator(Role1)]
