from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterOperator1(str, Enum):
    """Logical operator to combine conditions"""

    AND = "AND"
    OR = "OR"

    __str__ = str.__str__


FilterOperator1OrStr: TypeAlias = Annotated[FilterOperator1 | str, open_enum_validator(FilterOperator1)]
