from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cursor_info2 import CursorInfo2, CursorInfo2Dict
from .history_entry_dto import HistoryEntryDto, HistoryEntryDtoDict


class CursorResponseHistoryEntryDto(SdkBaseModel):
    """Cursor-paginated list of history entries"""

    content: Optional[list[HistoryEntryDto]] = UNSET
    """List of history entries in the current page"""

    cursor: Optional[CursorInfo2] = UNSET
    """Cursor metadata for fetching subsequent pages"""


class CursorResponseHistoryEntryDtoDict(TypedDict):
    content: NotRequired[list[HistoryEntryDtoDict]]
    cursor: NotRequired[CursorInfo2Dict]
