from pydantic import BaseModel,Field,ConfigDict, field_validator,model_validator
from typing import Annotated ,Self
from uuid import UUID


class WorkOrderCreate(BaseModel):

    model_config=ConfigDict(
        str_strip_whitespace=True,
        extra="forbid"
    )

    title: str = Field(min_length=3, max_length=120)
    description: str=Field(min_length=10, max_length=4000)
    equipment_id: Annotated[str, Field(pattern=r"^[A-Z0-9-]+$")]

    @field_validator("equipment_id", mode="before")
    @classmethod
    def norm_equipment_id(cls, value:object)-> object:

        if isinstance(value, str):
            return value.strip().upper()
        
        return value

    @field_validator("title", mode="after")
    @classmethod
    def title_check(cls, value:str)-> str:
        if not any(ch.isalpha()  for ch in value):
            raise ValueError("tittle don't have singlr alphabet")
        return  value

    @model_validator(mode="after")
    def check_desc_detail(Self)-> Self:
        
        if Self.title.casefold()== Self.description.casefold():
            raise ValueError("both can't be same title and desc")

        return Self


class WorkOrder(BaseModel):
    id: UUID
    title: str
    description: str
    equipment_id: str
    status: str


class WorkOderList(BaseModel):
    item: list[WorkOrder]
    total: int