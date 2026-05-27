import asyncio
import json

import aio_pika

from app.core.config import settings
from app.core.logger import logger
from app.messaging.events import NOTIFICATION_CREATED
from app.messaging.rabbitmq import get_connection
from app.services.scraper_service import extract_notifications
from app.services.unizar_service import fetch_notifications


async def publish_notification(
    channel: aio_pika.abc.AbstractChannel,
    notification: dict,
) -> None:
    exchange = channel.default_exchange
    await exchange.publish(
        aio_pika.Message(
            body=json.dumps(notification).encode(),
            content_type="application/json",
        ),
        routing_key=NOTIFICATION_CREATED,
    )
    logger.info(
        "Published notification event | news_number=%s",
        notification["news_number"],
    )


async def process_notifications(
    channel: aio_pika.abc.AbstractChannel,
) -> None:
    logger.info("Fetching UNIZAR page")
    html = await fetch_notifications()
    notifications = extract_notifications(html)

    logger.info(
        "Found %s matching notifications",
        len(notifications),
    )

    for notification in notifications:
        await publish_notification(channel, notification)
        logger.info(
            f"Published notification | news_number={notification['news_number']}"
        )


async def run() -> None:
    logger.info("Starting scraper worker")
    connection = await get_connection()
    async with connection:
        while True:
            try:
                channel = await connection.channel()
                await channel.declare_queue(
                    NOTIFICATION_CREATED,
                    durable=True,
                )
                await process_notifications(channel)
            except Exception as exc:
                logger.exception(
                    "Error processing notifications: %s",
                    exc,
                )
            await asyncio.sleep(
                settings.scraper_interval_seconds,
            )


if __name__ == "__main__":
    asyncio.run(run())
