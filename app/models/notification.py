from datetime import datetime
from pydantic import BaseModel


class Notification(BaseModel):
    call_code: str
    news_number: str
    title: str
    body: str = ""
    published_at: datetime | None = None
    url: str
    created_at: datetime | None = None
