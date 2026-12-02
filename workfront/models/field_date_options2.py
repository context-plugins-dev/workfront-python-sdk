from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.date_format1 import DateFormat1OrStr
from .enums.time_format1 import TimeFormat1OrStr


class FieldDateOptions2(SdkBaseModel):
    """Date options for date-type formulas"""

    date_format: Optional[DateFormat1OrStr] = Field(default=UNSET, alias="dateFormat")
    time_format: Optional[TimeFormat1OrStr] = Field(default=UNSET, alias="timeFormat")
    use_same_timezone_for_all_collaborators: Optional[bool] = Field(
        default=UNSET, alias="useSameTimezoneForAllCollaborators"
    )
    timezone_id: Optional[str] = Field(default=UNSET, alias="timezoneId")


class FieldDateOptions2Dict(TypedDict):
    date_format: NotRequired[DateFormat1OrStr]
    time_format: NotRequired[TimeFormat1OrStr]
    use_same_timezone_for_all_collaborators: NotRequired[bool]
    timezone_id: NotRequired[str]
