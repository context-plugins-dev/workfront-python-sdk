from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info2 import CursorInfo2, CursorInfo2Dict
from .field_dto import FieldDto, FieldDtoDict


class CursorResponseFieldDto(SdkBaseModel):
    """Cursor-paginated list of fields"""

    content: Optional[list[FieldDto]] = UNSET
    """List of fields in the current page"""

    cursor: Optional[CursorInfo2] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseFieldDtoDict(TypedDict):
    content: NotRequired[list[FieldDtoDict]]
    cursor: NotRequired[CursorInfo2Dict]
