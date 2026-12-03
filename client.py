
import asyncio
import json
import os

from dotenv import load_dotenv
from fastmcp import Client
from fastmcp.client.transports import PythonStdioTransport

load_dotenv()


async def ejecutar_herramienta(cliente, nombre, parametros):
    """Ejecuta una herramienta MCP y comprueba el resultado."""

    resultado = await cliente.call_tool(nombre, parametros)

    if resultado.is_error:
        raise RuntimeError(
            f"Error ejecutando {nombre}: {resultado.content}"
        )

    return resultado.data


async def main():

    github_transport = PythonStdioTransport(
        script_path="github_mcp/server.py"
    )

    teams_transport = PythonStdioTransport(
        script_path="teams_mcp/server.py"
    )

    async with Client(github_transport) as github:
        async with Client(teams_transport) as teams:

            print("GitHub MCP y Teams MCP conectados")

            print("\nCreando Pull Request en GitHub...")

            pr = await ejecutar_herramienta(
                github,
                "crear_pull_request",
                {
                    "titulo": "Integración GitHub MCP + Teams MCP",
                    "descripcion": (
                        "Prueba de integración entre dos "
                        "servidores MCP desarrollados en Python."
                    ),
                    "rama_origen": "feature/segunda-pr-mcp",
                    "rama_destino": "main"
                }
            )

            print(f"PR creada: {pr['url']}")

            print("\nPreparando notificación de Teams...")

            notificacion = await ejecutar_herramienta(
                teams,
                "notificar_pull_request",
                {
                    "titulo": pr["titulo"],
                    "url": pr["url"],
                    "autor": os.getenv("GITHUB_OWNER"),
                    "repositorio": (
                        f"{os.getenv('GITHUB_OWNER')}/"
                        f"{os.getenv('GITHUB_REPO')}"
                    )
                }
            )

            
            print("\nResultado Teams MCP:")
            print(
                json.dumps(
                    notificacion,
                    indent=2,
                    ensure_ascii=False
                )
            )

            print("\nIntegración MCP completada correctamente")


if __name__ == "__main__":
    asyncio.run(main())
