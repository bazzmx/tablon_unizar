from abc import ABC, abstractmethod
from app.models.notification import Notification


class NotificationProvider(ABC):
    @abstractmethod
    async def send_notification(self, notification: Notification):
        pass

    @staticmethod
    async def send(body_content: str):
        pass

    @staticmethod
    def build_message(notification: Notification):
        pass
