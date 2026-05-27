import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from jinja2 import Environment, FileSystemLoader
from app.core.config import settings
from app.models.notification import Notification
import os
from app.core.logger import logger
from app.notifications.base import NotificationProvider

BASE_DIR = os.path.dirname(__file__)
ENV = Environment(loader=FileSystemLoader(f"{BASE_DIR}/templates/"))


class EmailProvider(NotificationProvider):
    @staticmethod
    def build_message(notification: Notification) -> str:
        template = ENV.get_template("notification_email.html")
        body_content = template.render(notification=notification.model_dump())
        return body_content

    @staticmethod
    def send(body_content):
        html_message = MIMEMultipart()
        html_message["Subject"] = settings.mail_subject
        html_message["From"] = settings.mail_from
        html_message["To"] = settings.mail_to
        html_message.attach(MIMEText(body_content, "html"))
        html_message_body = html_message.as_string()

        with smtplib.SMTP_SSL(settings.smtp_server, 465) as server:
            server.login(settings.mail_from, settings.mail_password)
            server.sendmail(settings.mail_from, settings.mail_to, html_message_body)
            server.quit()

    async def send_notification(self, notification: Notification):
        logger.info(f"Sending notification {notification.call_code} to email")
        body_content = self.build_message(notification)
        self.send(body_content)
