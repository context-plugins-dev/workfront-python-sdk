from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cover_image_dto2 import CoverImageDto2, CoverImageDto2Dict
from .user_reference_dto1 import UserReferenceDto1, UserReferenceDto1Dict
from .user_reference_dto3 import UserReferenceDto3, UserReferenceDto3Dict


class RecordDto22(SdkBaseModel):
    """Record payload. Present on successful create, update, and patch items."""

    id: Optional[str] = UNSET
    """Unique identifier of the record"""

    created_by: Optional[UserReferenceDto3] = Field(default=UNSET, alias="createdBy")
    """User who created this entity"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """Date/time when this entity was created"""

    updated_by: Optional[UserReferenceDto1] = Field(default=UNSET, alias="updatedBy")
    """User who last updated this entity"""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """Date/time when this entity was last updated"""

    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    """ID of the record type this record belongs to"""

    data: Optional[dict[str, Any]] = UNSET
    """Field data for the record as key-value pairs where keys are field IDs"""

    thumbnail_url: Optional[str] = Field(default=UNSET, alias="thumbnailUrl")
    """URL of the record thumbnail image"""

    cover_image: Optional[CoverImageDto2] = Field(default=UNSET, alias="coverImage")
    """Cover image information for the record"""

    record_type_alias: Optional[str] = Field(default=UNSET, alias="recordTypeAlias")
    """Alias of the record type (only populated when aliased=true)"""


class RecordDto22Dict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[UserReferenceDto3Dict]
    created_at: NotRequired[str]
    updated_by: NotRequired[UserReferenceDto1Dict]
    updated_at: NotRequired[str]
    record_type_id: NotRequired[str]
    data: NotRequired[dict[str, Any]]
    thumbnail_url: NotRequired[str]
    cover_image: NotRequired[CoverImageDto2Dict]
    record_type_alias: NotRequired[str]
