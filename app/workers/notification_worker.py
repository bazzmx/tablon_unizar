import asyncio
import json

import aio_pika

from app.messaging.rabbitmq import get_connection, get_channel, declare_queue
from app.db.repositories.notification_repo import (
    create_notification,
)
from app.notifications.manager import NotificationManager
from app.messaging.events import NOTIFICATION_CREATED
from app.core.logger import logger


async def handle(message: aio_pika.IncomingMessage):
    logger.info("Received message: %s", message)
    manager = NotificationManager()
    async with message.process():
        data = json.loads(message.body)
        notification_flag = await create_notification(data)
        if notification_flag:
            await manager.send_notification(data)


async def run():
    logger.info("Starting notification worker")
    connection = await get_connection()

    async with connection:
        channel = await get_channel(connection)
        queue = await declare_queue(channel, NOTIFICATION_CREATED)

        await queue.consume(handle)
        await asyncio.Future()  # run forever


if __name__ == "__main__":
    asyncio.run(run())
