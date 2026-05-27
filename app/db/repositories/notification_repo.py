from datetime import datetime

from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from app.core.logger import logger
from app.db.models.notification import Notification
from app.db.session import AsyncSessionLocal


async def create_notification(notification: dict) -> bool:
    async with AsyncSessionLocal() as session:
        try:
            notification["published_at"] = datetime.strptime(
                notification["published_at"], "%Y-%m-%d"
            )
            session.add(Notification(**notification))
            await session.commit()
            logger.info(f"Creating notification {notification.get('news_number')}")
            return True
        except IntegrityError as e:
            await session.rollback()
            logger.error(e)
            return False


async def get_notifications():
    async with AsyncSessionLocal() as session:
        result = await session.execute(
            text("SELECT * FROM notifications ORDER BY published_at DESC")
        )
        return result.fetchall()
