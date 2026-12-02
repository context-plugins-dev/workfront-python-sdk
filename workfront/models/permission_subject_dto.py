from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type1 import Type1OrStr


class PermissionSubjectDto(SdkBaseModel):
    """A subject (user/group/team/role/company) granted explicit edit access in a RESTRICTED rule"""

    id: str
    """Identifier of the subject"""

    type_: Type1OrStr = Field(alias="type")
    """Type of the subject"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name of the subject, resolved from Redrock at read time"""


class PermissionSubjectDtoDict(TypedDict):
    id: str
    type_: Type1OrStr
    display_name: NotRequired[str]
