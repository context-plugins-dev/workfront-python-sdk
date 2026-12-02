from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .page_record_dto2 import PageRecordDto2, PageRecordDto2Dict
from .record_group_dto2 import RecordGroupDto2, RecordGroupDto2Dict


class RecordSearchPageDto(SdkBaseModel):
    """Paginated search response containing records and groups"""

    records: Optional[PageRecordDto2] = UNSET
    """Paginated records matching the search criteria"""

    groups: Optional[list[RecordGroupDto2]] = UNSET
    """List of record groups (if grouping was requested)"""


class RecordSearchPageDtoDict(TypedDict):
    records: NotRequired[PageRecordDto2Dict]
    groups: NotRequired[list[RecordGroupDto2Dict]]
