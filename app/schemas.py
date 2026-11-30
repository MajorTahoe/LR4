
from pydantic import BaseModel, Field, HttpUrl, ConfigDict, field_validator


class BookmarkCreate(BaseModel):
    url: HttpUrl
    description: str = Field(min_length=1, max_length=200)
    tags: list[str] = Field(default_factory=list, max_length=10)


class BookmarkUpdate(BaseModel):
    description: str = Field(min_length=1, max_length=200)
    tags: list[str] = Field(default_factory=list, max_length=10)


class BookmarkResponse(BaseModel):
    id: str
    url: HttpUrl
    description: str
    tags: list[str]

