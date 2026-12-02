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


if __name__ == "__main__":
    mcp.run()