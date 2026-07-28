from pydantic import BaseModel, HttpUrl, Field
from datetime import datetime

class BookmarkIn(BaseModel):
    url: HttpUrl
    title: str = Field(min_length=1, max_length=300)
    tags: list[str] = []
    notes: str = ''
    favorite: bool = False
    collection: str = 'inbox'

class BookmarkOut(BaseModel):
    id: int
    url: str
    title: str
    tags: list[str]
    notes: str
    favorite: bool
    collection: str = 'inbox'
    created_at: datetime
    model_config = {'from_attributes': True}
