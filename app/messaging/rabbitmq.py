import aio_pika
from app.core.logger import logger
from app.core.config import settings


async def get_connection():
    logger.info("Connecting to RabbitMQ")
    return await aio_pika.connect_robust(settings.rabbitmq_url, fail_fast=False)


async def get_channel(connection: aio_pika.Connection):
    logger.info("Creating channel")
    connection = await get_connection()
    return await connection.channel()


async def declare_queue(channel: aio_pika.Channel, queue_name: str):
    logger.info(f"Declaring queue {queue_name}")
    return await channel.declare_queue(queue_name, durable=True)
