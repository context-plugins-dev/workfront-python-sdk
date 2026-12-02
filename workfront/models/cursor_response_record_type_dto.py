from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info2 import CursorInfo2, CursorInfo2Dict
from .record_type_base_dto import RecordTypeBaseDto, RecordTypeBaseDtoDict


class CursorResponseRecordTypeDto(SdkBaseModel):
    """Cursor-paginated list of record types"""

    content: Optional[list[RecordTypeBaseDto]] = UNSET
    """List of record types in the current page"""

    cursor: Optional[CursorInfo2] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseRecordTypeDtoDict(TypedDict):
    content: NotRequired[list[RecordTypeBaseDtoDict]]
    cursor: NotRequired[CursorInfo2Dict]
