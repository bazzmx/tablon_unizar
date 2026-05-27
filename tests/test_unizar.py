import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from app.services.unizar_service import (
    fetch_notifications,
    URL,
    HEADERS,
)


@pytest.mark.asyncio
async def test_fetch_notifications_success():
    page = 2

    expected_payload = {
        "app": "touz",
        "accion": "lista_anuncios",
        "pagina": page,
        "activos": "1",
        "categoria": "",
        "busqueda": "",
    }

    expected_response = {
        "results": [
            {"id": 1, "title": "Test notification"},
        ]
    }

    mock_response = MagicMock()
    mock_response.json.return_value = expected_response
    mock_response.raise_for_status.return_value = None

    mock_client = AsyncMock()
    mock_client.post.return_value = mock_response

    with patch("httpx.AsyncClient") as mock_async_client:
        mock_async_client.return_value.__aenter__.return_value = mock_client

        result = await fetch_notifications(page=page)

        mock_client.post.assert_awaited_once_with(
            URL,
            data=expected_payload,
        )

        mock_async_client.assert_called_once_with(
            timeout=30,
            headers=HEADERS,
        )

        mock_response.raise_for_status.assert_called_once()

        assert result == expected_response
