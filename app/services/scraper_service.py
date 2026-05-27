from app.core.config import settings
from app.core.logger import logger
import re


def extract_notifications(data: dict) -> list[dict]:
    results = []

    for item in data.get("anuncios", []):
        title = item.get("titulo", "")

        if not re.match(settings.call_code, title, re.IGNORECASE):
            continue

        logger.info(f"Found notification {item.get('nuregistro')}")
        results.append(
            {
                "call_code": settings.call_code,
                "news_number": item.get("nuregistro"),
                "title": title,
                "body": item.get("resumen"),
                "published_at": item.get("fpublicacion"),
                "url": f"https://sede.unizar.es/?app=touz&opcion=mostrar&id={item.get('id', '')}",
            }
        )

    return results
