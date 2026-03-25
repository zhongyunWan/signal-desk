from datetime import datetime

from pydantic import BaseModel, HttpUrl


class LinkCreate(BaseModel):
    url: HttpUrl
    title: str = ""
    description: str = ""


class LinkOut(BaseModel):
    id: int
    url: str
    title: str
    description: str
    created_at: datetime

    model_config = {"from_attributes": True}
