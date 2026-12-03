
import os
import httpx

from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

mcp = FastMCP("Teams MCP")

TEAMS_WEBHOOK_URL = os.getenv("TEAMS_WEBHOOK_URL")
TEAMS_MOCK = os.getenv("TEAMS_MOCK", "true").lower() == "true"


@mcp.tool
async def notificar_pull_request(
    titulo: str,
    url: str,
    autor: str,
    repositorio: str
) -> dict:
    """Prepara y envía una notificación de PR a Microsoft Teams."""

    if not titulo.strip():
        raise ValueError("El título es obligatorio")

    if not url.startswith("https://github.com/"):
        raise ValueError("La URL debe pertenecer a GitHub")

    mensaje = (
        "🔔 Nueva Pull Request\n\n"
        f"Repositorio: {repositorio}\n"
        f"Título: {titulo}\n"
        f"Autor: {autor}\n"
        f"Enlace: {url}"
    )

    # Modo pruebas: no se envía nada a Teams
    if TEAMS_MOCK:
        return {
            "modo": "simulacion",
            "notificacion_enviada": False,
            "mensaje": mensaje
        }

    if not TEAMS_WEBHOOK_URL:
        raise ValueError("TEAMS_WEBHOOK_URL no configurada")

    # El modo real requerirá autenticación OAuth
    # y el formato de tarjeta admitido por Teams.
    raise NotImplementedError(
        "Envío real pendiente de autenticación Microsoft Entra"
    )


if __name__ == "__main__":
    mcp.run()
