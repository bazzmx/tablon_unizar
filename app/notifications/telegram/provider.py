import telegram

from app.core.config import settings
from app.models.notification import Notification
from app.notifications.base import NotificationProvider
from app.core.logger import logger

bot = telegram.Bot(token=settings.telegram_bot_token)


class TelegramProvider(NotificationProvider):
    @staticmethod
    def build_message(
        notification: Notification,
    ) -> str:
        published_at = (
            notification.published_at.strftime("%d/%m/%Y")
            if notification.published_at
            else "N/D"
        )

        return (
            "📢 Nueva notificación UNIZAR\n\n"
            f"{notification.call_code}\n\n"
            f"Título:\n"
            f"{notification.title}\n\n"
            f"Número:\n"
            f"{notification.news_number}\n\n"
            f"Fecha:\n"
            f"{published_at}\n\n"
            f"🔗 {notification.url}"
        )

    @staticmethod
    async def send(message: str):
        await bot.send_message(chat_id=settings.telegram_chat_id, text=message)

    async def send_notification(self, notification: Notification):
        logger.info(f"Sending notification {notification.call_code} to telegram")
        message = self.build_message(notification)
        await self.send(message=message)
