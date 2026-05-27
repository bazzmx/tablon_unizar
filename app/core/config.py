from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    @property
    def notification_method(self) -> list[str]:
        return [
            provider.strip().lower()
            for provider in self.notification_method_config.split(",")
            if provider.strip()
        ]

    app_name: str = "UNIZAR Notifications API"
    debug: bool = False

    postgres_host: str = ""
    postgres_port: int = 5432
    postgres_user: str = ""
    postgres_password: str = ""
    postgres_db: str = ""

    rabbitmq_url: str = ""

    mail_password: str = ""
    mail_to: str = ""
    mail_from: str = ""
    mail_subject: str = ""
    mail_smtp_server: str = ""
    mail_port: int = 465

    telegram_bot_token: str = ""
    telegram_chat_id: str = ""

    notification_method_config: str = Field(
        default="telegram", alias="NOTIFICATION_METHOD"
    )

    call_code: str = ""
    scraper_interval_seconds: int = 3600

    unizar_url: str = "https://sede.unizar.es/?app=touz"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
