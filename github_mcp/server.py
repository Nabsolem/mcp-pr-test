
import os
import httpx

from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

mcp = FastMCP("GitHub MCP")

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_OWNER = os.getenv("GITHUB_OWNER")
GITHUB_REPO = os.getenv("GITHUB_REPO")

BASE_URL = "https://api.github.com"


def validar_configuracion():
    """Comprueba que la configuración de GitHub está completa."""
    if not all([GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO]):
        raise ValueError("Configuración de GitHub incompleta")


def obtener_headers():
    """Devuelve las cabeceras necesarias para GitHub."""
    return {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }


def validar_respuesta(response: httpx.Response):
    """Gestiona los errores devueltos por GitHub."""

    if response.is_success:
        return

    try:
        error = response.json()
        mensaje = error.get("message", "Error desconocido")
        detalles = error.get("errors", [])

    except (ValueError, AttributeError):
        mensaje = "Respuesta de error no estructurada"
        detalles = []

    mensajes = {
        401: "Token inválido o caducado",
        403: "Permisos insuficientes o límite de API",
        404: "Repositorio o recurso no encontrado",
        422: "Datos inválidos o Pull Request duplicada",
        429: "Demasiadas solicitudes",
    }

    descripcion = mensajes.get(
        response.status_code,
        "Error en la API de GitHub"
    )

    raise ValueError(
        f"GitHub API [{response.status_code}]: {descripcion}\n"
        f"Mensaje: {mensaje}\n"
        f"Detalles: {detalles}"
    )


@mcp.tool
async def listar_pull_requests() -> list:
    """Lista las Pull Requests abiertas del repositorio."""

    validar_configuracion()

    url = (
        f"{BASE_URL}/repos/"
        f"{GITHUB_OWNER}/{GITHUB_REPO}/pulls"
    )

    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(
            url,
            headers=obtener_headers(),
            params={"state": "open"},
        )

    validar_respuesta(response)
    pulls = response.json()

    return [
        {
            "numero": pr["number"],
            "titulo": pr["title"],
            "autor": pr["user"]["login"],
            "url": pr["html_url"],
            "rama_origen": pr["head"]["ref"],
            "rama_destino": pr["base"]["ref"],
        }
        for pr in pulls
    ]


@mcp.tool
async def crear_pull_request(
    titulo: str,
    descripcion: str,
    rama_origen: str,
    rama_destino: str = "main"
) -> dict:
    """
    Crea una Pull Request en GitHub.

    Args:
        titulo: Título de la PR.
        descripcion: Descripción de los cambios.
        rama_origen: Rama que contiene los cambios.
        rama_destino: Rama a la que queremos fusionar.
    """

    validar_configuracion()

    if not titulo.strip():
        raise ValueError("El título de la PR es obligatorio")

    if not rama_origen.strip():
        raise ValueError("La rama de origen es obligatoria")

    if rama_origen == rama_destino:
        raise ValueError(
            "La rama de origen y destino no pueden ser iguales"
        )

    url = (
        f"{BASE_URL}/repos/"
        f"{GITHUB_OWNER}/{GITHUB_REPO}/pulls"
    )

    payload = {
        "title": titulo,
        "body": descripcion,
        "head": rama_origen,
        "base": rama_destino,
        "draft": False,
    }

    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.post(
            url,
            headers=obtener_headers(),
            json=payload,
        )

    validar_respuesta(response)
    pr = response.json()

    return {
        "creada": True,
        "numero": pr["number"],
        "titulo": pr["title"],
        "url": pr["html_url"],
        "estado": pr["state"],
        "rama_origen": pr["head"]["ref"],
        "rama_destino": pr["base"]["ref"],
    }


if __name__ == "__main__":
    mcp.run()
