from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .record_bulk_item_error_dto2 import RecordBulkItemErrorDto2, RecordBulkItemErrorDto2Dict
from .record_dto22 import RecordDto22, RecordDto22Dict


class RecordBulkResultItemDtoObject(SdkBaseModel):
    """Result for one input item in a bulk record operation."""

    request_index: Optional[int] = Field(default=UNSET, alias="requestIndex")
    """Zero-based index of the input item."""

    id: Optional[str] = UNSET
    """Record ID for this item when available."""

    status: Optional[StatusOrStr] = UNSET
    """Per-item operation status."""

    error: Optional[RecordBulkItemErrorDto2] = UNSET
    """Error payload. Present only when status is error."""

    record: Optional[RecordDto22] = UNSET
    """Record payload. Present on successful create, update, and patch items."""


class RecordBulkResultItemDtoObjectDict(TypedDict):
    request_index: NotRequired[int]
    id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    error: NotRequired[RecordBulkItemErrorDto2Dict]
    record: NotRequired[RecordDto22Dict]
