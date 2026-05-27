import pytest

from app.services.scraper_service import extract_notifications
from app.services.unizar_service import fetch_notifications


@pytest.mark.asyncio
async def test_scraper():
    json_data = await fetch_notifications()
    notifications = extract_notifications(json_data)
    assert isinstance(notifications, list)
