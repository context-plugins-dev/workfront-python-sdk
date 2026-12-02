from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.return_type import ReturnTypeOrStr
from .field_date_options2 import FieldDateOptions2, FieldDateOptions2Dict
from .field_number_options2 import FieldNumberOptions2, FieldNumberOptions2Dict


class FieldFormulaOptionsDto(SdkBaseModel):
    """Formula field options"""

    formula: Optional[str] = UNSET
    """Formula expression"""

    return_type: Optional[ReturnTypeOrStr] = Field(default=UNSET, alias="returnType")
    """Return type of the formula"""

    number_options: Optional[FieldNumberOptions2] = Field(default=UNSET, alias="numberOptions")
    """Number options for number-type formulas"""

    date_options: Optional[FieldDateOptions2] = Field(default=UNSET, alias="dateOptions")
    """Date options for date-type formulas"""


class FieldFormulaOptionsDtoDict(TypedDict):
    formula: NotRequired[str]
    return_type: NotRequired[ReturnTypeOrStr]
    number_options: NotRequired[FieldNumberOptions2Dict]
    date_options: NotRequired[FieldDateOptions2Dict]
