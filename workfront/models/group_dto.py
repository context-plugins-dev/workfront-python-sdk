from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.direction2 import Direction2OrStr


class GroupDto(SdkBaseModel):
    """Grouping specification"""

    field_id: str = Field(alias="fieldId")
    """ID or alias of the field to group by"""

    direction: Optional[Direction2OrStr] = UNSET
    """Sort direction for the grouped values (asc or desc). Defaults to asc if omitted."""


class GroupDtoDict(TypedDict):
    field_id: str
    direction: NotRequired[Direction2OrStr]
