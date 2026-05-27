from app.core.config import settings
from app.models.notification import Notification
from app.notifications.email.provider import EmailProvider
from app.notifications.telegram.provider import TelegramProvider
from app.core.logger import logger


class NotificationManager:
    def __init__(self):
        self.providers = []

        for method in settings.notification_method:
            if method == "email":
                self.providers.append(EmailProvider())
            elif method == "telegram":
                self.providers.append(TelegramProvider())

    async def send_notification(self, notification: dict):
        notification = Notification(**notification)
        logger.info(f"Sending notification {notification.call_code} to providers")
        for provider in self.providers:
            await provider.send_notification(notification)
