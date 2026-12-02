from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selected1 import Selected1OrStr


class GroupColoring(SdkBaseModel):
    selected: Optional[Selected1OrStr] = UNSET


class GroupColoringDict(TypedDict):
    selected: NotRequired[Selected1OrStr]
