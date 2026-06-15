from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CountryRead(BaseModel):
    id: UUID
    name: str = Field(min_length=1, max_length=100)
    country_code: str = Field(min_length=2, max_length=2)
    default_currency: str = Field(min_length=3, max_length=3)

    model_config = ConfigDict(from_attributes=True)


class CountryListResponse(BaseModel):
    items: list[CountryRead]
