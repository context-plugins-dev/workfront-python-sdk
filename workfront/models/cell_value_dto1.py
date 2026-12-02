from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_snapshot_dto1 import FieldSnapshotDto1, FieldSnapshotDto1Dict


class CellValueDto1(SdkBaseModel):
    """Field state before the change"""

    value: Optional[Any] = UNSET
    """The stored value of the field at the time of the change"""

    field_snapshot: Optional[FieldSnapshotDto1] = Field(default=UNSET, alias="fieldSnapshot")
    """Snapshot of the field metadata at the time of the change"""


class CellValueDto1Dict(TypedDict):
    value: NotRequired[Any]
    field_snapshot: NotRequired[FieldSnapshotDto1Dict]
