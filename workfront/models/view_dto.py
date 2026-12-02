from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_workfront_planning_api_version2_views_api import TypeWorkfrontPlanningApiVersion2ViewsApiOrStr
from .group_dto_workfront_planning_api_version2_views_api import (
    GroupDtoWorkfrontPlanningApiVersion2ViewsApi,
    GroupDtoWorkfrontPlanningApiVersion2ViewsApiDict,
)
from .sort_dto import SortDto, SortDtoDict
from .unions.filter_node_dto import FilterNodeDto, FilterNodeDtoDict
from .user_reference_dto1 import UserReferenceDto1, UserReferenceDto1Dict
from .user_reference_dto1_workfront_record_types_api import (
    UserReferenceDto1WorkfrontRecordTypesApi,
    UserReferenceDto1WorkfrontRecordTypesApiDict,
)
from .view_metadata_dto1 import ViewMetadataDto1, ViewMetadataDto1Dict


class ViewDto(SdkBaseModel):
    """View data containing all view properties"""

    id: Optional[str] = UNSET
    """Unique identifier of the entity"""

    created_by: Optional[UserReferenceDto1WorkfrontRecordTypesApi] = Field(default=UNSET, alias="createdBy")
    """User who created this entity"""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """Date/time when this entity was created"""

    updated_by: Optional[UserReferenceDto1] = Field(default=UNSET, alias="updatedBy")
    """User who last updated this entity"""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """Date/time when this entity was last updated"""

    name: str
    """Name of the view. Maximum 255 characters; cannot be blank. Each record type allows up to 100 personal views."""

    type_: TypeWorkfrontPlanningApiVersion2ViewsApiOrStr = Field(alias="type")
    """Type of the view (TABLE, TIMELINE, CALENDAR, LIST, GALLERY)"""

    record_type_id: Optional[str] = Field(default=UNSET, alias="recordTypeId")
    """ID of the record type this view belongs to"""

    filter: Optional[list[FilterNodeDto]] = UNSET
    """Filter conditions applied to records in this view"""

    grouping: Optional[list[GroupDtoWorkfrontPlanningApiVersion2ViewsApi]] = UNSET
    """Grouping configuration for records in this view"""

    sorting: Optional[list[SortDto]] = UNSET
    """Sorting configuration for records in this view"""

    metadata: Optional[ViewMetadataDto1] = UNSET
    """View-specific metadata (column widths, date fields, etc.)"""

    is_hidden: Optional[bool] = Field(default=UNSET, alias="isHidden")
    """Whether this view is hidden from the view list"""

    is_public_shared: Optional[bool] = Field(default=UNSET, alias="isPublicShared")
    """Whether this view is publicly shared via a link"""

    is_restricted: Optional[bool] = Field(default=UNSET, alias="isRestricted")
    """Whether this view is restricted (limited access for global/dynamic record types)"""


class ViewDtoDict(TypedDict):
    id: NotRequired[str]
    created_by: NotRequired[UserReferenceDto1WorkfrontRecordTypesApiDict]
    created_at: NotRequired[str]
    updated_by: NotRequired[UserReferenceDto1Dict]
    updated_at: NotRequired[str]
    name: str
    type_: TypeWorkfrontPlanningApiVersion2ViewsApiOrStr
    record_type_id: NotRequired[str]
    filter: NotRequired[list[FilterNodeDtoDict]]
    grouping: NotRequired[list[GroupDtoWorkfrontPlanningApiVersion2ViewsApiDict]]
    sorting: NotRequired[list[SortDtoDict]]
    metadata: NotRequired[ViewMetadataDto1Dict]
    is_hidden: NotRequired[bool]
    is_public_shared: NotRequired[bool]
    is_restricted: NotRequired[bool]
