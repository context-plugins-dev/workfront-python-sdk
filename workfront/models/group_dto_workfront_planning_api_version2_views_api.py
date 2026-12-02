from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction_workfront_planning_api_version2_views_api import (
    DirectionWorkfrontPlanningApiVersion2ViewsApiOrStr,
)


class GroupDtoWorkfrontPlanningApiVersion2ViewsApi(SdkBaseModel):
    """Grouping specification"""

    field_id: str = Field(alias="fieldId")
    """ID or alias of the field to group by"""

    direction: Optional[DirectionWorkfrontPlanningApiVersion2ViewsApiOrStr] = UNSET
    """Sort direction for the grouped values (asc or desc). Defaults to asc if omitted."""


class GroupDtoWorkfrontPlanningApiVersion2ViewsApiDict(TypedDict):
    field_id: str
    direction: NotRequired[DirectionWorkfrontPlanningApiVersion2ViewsApiOrStr]
