from fastapi import APIRouter
from app.db.repositories.notification_repo import get_notifications
from app.schemas.notification import NotificationResponse

router = APIRouter(prefix="/notifications", tags=["notifications"])


@router.get("/saved", response_model=list[NotificationResponse])
async def get_saved_notifications():
    notifications = await get_notifications()
    return notifications
