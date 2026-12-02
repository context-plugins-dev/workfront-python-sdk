from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeFormatWorkfrontRecordTypesApi(str, Enum):
    H12 = "h12"
    H24 = "h24"

    __str__ = str.__str__


TimeFormatWorkfrontRecordTypesApiOrStr: TypeAlias = Annotated[
    TimeFormatWorkfrontRecordTypesApi | str, open_enum_validator(TimeFormatWorkfrontRecordTypesApi)
]
