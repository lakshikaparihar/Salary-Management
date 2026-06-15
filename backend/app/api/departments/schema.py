from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class DepartmentRead(BaseModel):
    id: UUID
    name: str = Field(min_length=1, max_length=100)

    model_config = ConfigDict(from_attributes=True)


class DepartmentListResponse(BaseModel):
    items: list[DepartmentRead]
