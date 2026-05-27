from pydantic import BaseModel, ConfigDict
from datetime import datetime


class NotificationResponse(BaseModel):
    call_code: str
    news_number: str
    title: str
    published_at: datetime | None = None
    url: str

    model_config = ConfigDict(from_attributes=True)
