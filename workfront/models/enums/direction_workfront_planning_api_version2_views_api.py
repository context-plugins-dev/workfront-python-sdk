from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectionWorkfrontPlanningApiVersion2ViewsApi(str, Enum):
    """Sort direction for the grouped values (asc or desc). Defaults to asc if omitted."""

    ASC = "asc"
    DESC = "desc"

    __str__ = str.__str__


DirectionWorkfrontPlanningApiVersion2ViewsApiOrStr: TypeAlias = Annotated[
    DirectionWorkfrontPlanningApiVersion2ViewsApi | str,
    open_enum_validator(DirectionWorkfrontPlanningApiVersion2ViewsApi),
]
