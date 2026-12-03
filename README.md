# GitHub & Microsoft Teams MCP Integration

Integración de dos servidores **Model Context Protocol (MCP)** desarrollados en Python para automatizar la gestión de Pull Requests en GitHub y preparar notificaciones para Microsoft Teams.

## 1. Objetivo

Desarrollar un prototipo que demuestre cómo dos servidores MCP independientes pueden colaborar mediante un cliente común.

El sistema permite:

- Consultar Pull Requests abiertas en GitHub.
- Crear nuevas Pull Requests entre ramas.
- Preparar notificaciones con la información de las PR.
- Coordinar ambos servidores mediante un cliente MCP desarrollado en Python.

## 2. Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.13 | Lenguaje principal |
| FastMCP | Desarrollo de servidores y cliente MCP |
| HTTPX | Comunicación con la API REST de GitHub |
| python-dotenv | Gestión de variables de entorno |
| Git | Control de versiones |
| Visual Studio Code | Entorno de desarrollo |
| Microsoft Teams Workflows | Integración de notificaciones, pendiente de autenticación |

## 3. Arquitectura

El proyecto está compuesto por tres componentes:

**GitHub MCP**

Servidor encargado de comunicarse con la API REST de GitHub.

Herramientas disponibles:

- `listar_pull_requests()`: obtiene las Pull Requests abiertas.
- `crear_pull_request()`: crea una nueva Pull Request entre dos ramas.

**Teams MCP**

Servidor encargado de preparar las notificaciones destinadas a Microsoft Teams.

Herramienta disponible:

- `notificar_pull_request()`: recibe el título, URL, autor y repositorio de una PR y genera el mensaje correspondiente.

Actualmente funciona en modo simulación.

**Cliente MCP**

Aplicación Python que se conecta a ambos servidores mediante el protocolo MCP y coordina sus operaciones.

Flujo de ejecución:

1. El cliente inicia la conexión con GitHub MCP.
2. Solicita la creación de una Pull Request.
3. Recibe los datos de la PR creada.
4. Invoca la herramienta de Teams MCP.
5. Obtiene el resultado de la notificación simulada.

## 4. Estructura del proyecto

```text
github-teams-mcp/
├── github_mcp/
│   └── server.py
├── teams_mcp/
│   └── server.py
├── client.py
├── .env
├── .gitignore
└── requirements.txt
```

El archivo `.env` y el entorno virtual no deben incluirse en el repositorio.

## 5. Instalación

**Requisitos:** Python 3.13 y Git.

Crear el entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
pip install fastmcp httpx python-dotenv
```

## 6. Configuración

Crear un archivo `.env` en la raíz del proyecto:

```dotenv
GITHUB_TOKEN=your_github_token
GITHUB_OWNER=your_github_username
GITHUB_REPO=your_repository

TEAMS_MOCK=true
```

El token de GitHub debe disponer de permisos limitados al repositorio de pruebas, incluyendo lectura y escritura de Pull Requests.

No incluir credenciales reales en el código fuente ni en Git.

## 7. Ejecución

Para ejecutar la integración:

```powershell
python client.py
```

El cliente inicia automáticamente ambos servidores MCP.

**Importante:** la versión actual del cliente crea una PR utilizando ramas previamente configuradas. Estas deben existir en GitHub y contener cambios pendientes. Ejecutar varias veces la misma operación puede provocar un error por duplicidad.

Para probar individualmente cada servidor:

```powershell
fastmcp dev inspector github_mcp/server.py
```

```powershell
fastmcp dev inspector teams_mcp/server.py
```

## 8. Pruebas realizadas

Se han completado satisfactoriamente las siguientes pruebas:

- Conexión de ambos servidores mediante MCP Inspector.
- Consulta de Pull Requests mediante la API de GitHub.
- Creación de Pull Requests reales.
- Ejecución de la herramienta de notificación en modo simulación.
- Comunicación entre los dos servidores a través del cliente Python.

**Resultado de integración:**

Se creó correctamente la Pull Request #2 en el repositorio de pruebas.

[Ver Pull Request #2](https://github.com/Nabsolem/mcp-pr-test/pull/2)

El cliente recibió los datos de GitHub y los transmitió al MCP de Teams, que generó correctamente el mensaje de notificación simulada.

## 9. Limitaciones actuales

El proyecto es un prototipo funcional, no una integración preparada para producción.

- El envío real a Microsoft Teams está pendiente de implementar la autenticación corporativa.
- La integración con ChatGPT todavía no está configurada.
- La coordinación de herramientas se realiza mediante un cliente Python con ejecución secuencial, sin intervención de un agente de IA.
- No se ha implementado persistencia de ejecuciones ni control automático de PR duplicadas.

## 10. Posibles mejoras

- Integración real con Microsoft Teams mediante autenticación OAuth.
- Conexión de ambos servidores a ChatGPT u otro cliente MCP compatible.
- Selección dinámica de repositorios y ramas.
- Control de duplicados y reintentos.
- Pruebas automatizadas.
- Ampliación de herramientas para consultar estados y revisiones de PR.

## 11. Conclusión

El proyecto demuestra la viabilidad de integrar dos servicios externos mediante servidores MCP independientes desarrollados en Python.

Se ha validado la creación de Pull Requests reales y la comunicación entre ambos servidores, dejando preparada la estructura para futuras integraciones con agentes de IA y Microsoft Teams.