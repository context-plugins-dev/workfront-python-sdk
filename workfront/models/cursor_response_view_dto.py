from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info2 import CursorInfo2, CursorInfo2Dict
from .view_dto import ViewDto, ViewDtoDict


class CursorResponseViewDto(SdkBaseModel):
    """Cursor-paginated list of views"""

    content: Optional[list[ViewDto]] = UNSET
    """List of views in the current page"""

    cursor: Optional[CursorInfo2] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseViewDtoDict(TypedDict):
    content: NotRequired[list[ViewDtoDict]]
    cursor: NotRequired[CursorInfo2Dict]
