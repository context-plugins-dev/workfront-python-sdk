from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency1 import Currency1OrStr
from .enums.visualization_type1 import VisualizationType1OrStr


class FieldNumberOptions2(SdkBaseModel):
    """Number options for number-type formulas"""

    precision: Optional[int] = UNSET
    allow_negatives: Optional[bool] = Field(default=UNSET, alias="allowNegatives")
    currency: Optional[Currency1OrStr] = UNSET
    visualization_type: Optional[VisualizationType1OrStr] = Field(default=UNSET, alias="visualizationType")


class FieldNumberOptions2Dict(TypedDict):
    precision: NotRequired[int]
    allow_negatives: NotRequired[bool]
    currency: NotRequired[Currency1OrStr]
    visualization_type: NotRequired[VisualizationType1OrStr]
