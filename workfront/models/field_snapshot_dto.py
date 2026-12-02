from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_date_options_dto1 import FieldDateOptionsDto1, FieldDateOptionsDto1Dict
from .field_number_options_dto2 import FieldNumberOptionsDto2, FieldNumberOptionsDto2Dict
from .field_option_dto import FieldOptionDto, FieldOptionDtoDict
from .field_user_options_dto2 import FieldUserOptionsDto2, FieldUserOptionsDto2Dict


class FieldSnapshotDto(SdkBaseModel):
    """Snapshot of field metadata captured at the time of the change"""

    id: Optional[str] = UNSET
    """ID of the field"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Type of the field"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name of the field"""

    description: Optional[str] = UNSET
    """Description of the field"""

    has_error: Optional[bool] = Field(default=UNSET, alias="hasError")
    """Whether the field has a configuration error"""

    options: Optional[list[FieldOptionDto]] = UNSET
    """Options for single-select or multi-select fields"""

    date_options: Optional[FieldDateOptionsDto1] = Field(default=UNSET, alias="dateOptions")
    """Date-specific configuration options"""

    number_options: Optional[FieldNumberOptionsDto2] = Field(default=UNSET, alias="numberOptions")
    """Number-specific configuration options"""

    user_options: Optional[FieldUserOptionsDto2] = Field(default=UNSET, alias="userOptions")
    """User-specific configuration options"""


class FieldSnapshotDtoDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    has_error: NotRequired[bool]
    options: NotRequired[list[FieldOptionDtoDict]]
    date_options: NotRequired[FieldDateOptionsDto1Dict]
    number_options: NotRequired[FieldNumberOptionsDto2Dict]
    user_options: NotRequired[FieldUserOptionsDto2Dict]
