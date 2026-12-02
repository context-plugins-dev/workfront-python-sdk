from __future__ import annotations

from typing import TypeAlias

from ..filter_condition_dto import FilterConditionDto, FilterConditionDtoDict
from ..filter_group_dto import FilterGroupDto, FilterGroupDtoDict

FilterNodeDto: TypeAlias = FilterConditionDto | FilterGroupDto
"""A node in the filter tree: either a leaf condition or a nested group"""

FilterNodeDtoDict: TypeAlias = FilterConditionDtoDict | FilterGroupDtoDict
