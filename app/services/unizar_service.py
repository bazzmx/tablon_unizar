import httpx

from app.core.logger import logger

URL = "https://sede.unizar.es/sede_ajax.php"

HEADERS = {
    "Accept": "application/json, text/javascript, */*; q=0.01",
    "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
    "Origin": "https://sede.unizar.es",
    "Referer": "https://sede.unizar.es/?app=touz",
    "X-Requested-With": "XMLHttpRequest",
    "User-Agent": "Mozilla/5.0",
}


async def fetch_notifications(page: int = 1) -> dict:
    payload = {
        "app": "touz",
        "accion": "lista_anuncios",
        "pagina": page,
        "activos": "1",
        "categoria": "",
        "busqueda": "",
    }

    async with httpx.AsyncClient(timeout=30, headers=HEADERS) as client:
        r = await client.post(URL, data=payload)

    r.raise_for_status()

    logger.info(f"Fetched page {page}")

    return r.json()
