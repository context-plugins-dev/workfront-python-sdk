from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VisualizationType1(str, Enum):
    TEXT = "TEXT"
    PROGRESS_BAR = "PROGRESS_BAR"
    PROGRESS_CIRCLE = "PROGRESS_CIRCLE"

    __str__ = str.__str__


VisualizationType1OrStr: TypeAlias = Annotated[VisualizationType1 | str, open_enum_validator(VisualizationType1)]
