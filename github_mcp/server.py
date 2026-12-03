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


@mcp.tool
async def listar_pull_requests() -> list:
    """Lista las Pull Requests abiertas del repositorio."""

    if not all([GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO]):
        raise ValueError("Configuración de GitHub incompleta")

    url = (
        f"{BASE_URL}/repos/"
        f"{GITHUB_OWNER}/{GITHUB_REPO}/pulls"
    )

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(
            url,
            headers=headers,
            params={"state": "open"},
        )

        response.raise_for_status()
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
    """Crea una Pull Request en GitHub."""

    if not all([GITHUB_TOKEN, GITHUB_OWNER, GITHUB_REPO]):
        raise ValueError("Configuración de GitHub incompleta")

    if not titulo.strip():
        raise ValueError("El título es obligatorio")

    if not rama_origen.strip() or not rama_destino.strip():
        raise ValueError("Las ramas son obligatorias")

    if rama_origen == rama_destino:
        raise ValueError(
            "La rama de origen y destino no pueden ser iguales"
        )

    url = (
        f"{BASE_URL}/repos/"
        f"{GITHUB_OWNER}/{GITHUB_REPO}/pulls"
    )

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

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
            headers=headers,
            json=payload
        )

    if not response.is_success:
        try:
            error = response.json()
            mensaje = error.get("message", "Error desconocido")
            detalles = error.get("errors", [])
        except ValueError:
            mensaje = response.text[:500]
            detalles = []

        raise ValueError(
            f"GitHub API [{response.status_code}]\n"
            f"Mensaje: {mensaje}\n"
            f"Detalles: {detalles}"
        )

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