# GitHub & Teams MCP

Integración de GitHub y Microsoft Teams mediante **Model Context Protocol (MCP)**, utilizando Python y FastMCP.

## 1. Necesidad

En los equipos de desarrollo, crear una Pull Request en GitHub no siempre garantiza que las personas encargadas de revisarla reciban la información en el momento adecuado.

Habitualmente, el desarrollador tiene que realizar dos acciones:

1. Crear la Pull Request en GitHub.
2. Comunicar al equipo que hay cambios pendientes de revisión.

Esto implica cambiar de herramienta y compartir manualmente información que ya está disponible en GitHub.

**La necesidad es conectar ambas operaciones para simplificar la comunicación entre desarrollo y equipo.**

## 2. Solución planteada

Se ha desarrollado una integración basada en dos servidores MCP independientes:

- **GitHub MCP:** permite consultar y crear Pull Requests mediante la API de GitHub.
- **Teams MCP:** recibe la información de una Pull Request y prepara la notificación correspondiente.

Ambos servidores se comunican mediante un cliente MCP desarrollado en Python.

El objetivo de utilizar MCP es disponer de herramientas independientes que puedan ser utilizadas por clientes compatibles y, posteriormente, por asistentes de inteligencia artificial.

## 3. Arquitectura

```text
                 Cliente MCP
                      |
                      v
                 GitHub MCP
                      |
                      v
                 API GitHub
                      |
                      v
               Pull Request
                      |
                      v
                 Cliente MCP
                      |
                      v
                  Teams MCP
                      |
                      v
                Notificación
```

Cada servidor mantiene una responsabilidad concreta.

El cliente coordina las operaciones y transmite la información entre ambos servidores mediante el protocolo MCP.

## 4. Funcionalidades

### GitHub MCP

**listar_pull_requests()**

Consulta las Pull Requests abiertas del repositorio configurado.

**crear_pull_request()**

Permite crear una Pull Request indicando:

- Título.
- Descripción.
- Rama de origen.
- Rama de destino.

La herramienta devuelve el identificador, título, estado y enlace de la PR creada.

### Teams MCP

**notificar_pull_request()**

Procesa los datos de una Pull Request y genera una notificación que incluye:

- Repositorio.
- Título de la PR.
- Autor.
- Enlace a GitHub.

Dispone de un modo de pruebas para validar las notificaciones localmente. El envío real a Teams requiere configurar la autenticación correspondiente.

### Cliente MCP

El cliente Python permite conectar ambos servidores y ejecutar sus herramientas de forma coordinada.

## 5. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python 3.13 | Lenguaje de desarrollo |
| FastMCP | Servidores y cliente MCP |
| HTTPX | Comunicación con APIs REST |
| GitHub REST API | Gestión de Pull Requests |
| Microsoft Teams Workflows | Integración de notificaciones |
| python-dotenv | Gestión de configuración |
| Git | Control de versiones |
| Visual Studio Code | Entorno de desarrollo |

## 6. Estructura del proyecto

```text
github-teams-mcp/
├── github_mcp/
│   └── server.py
├── teams_mcp/
│   └── server.py
├── client.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Instalación

### Clonar el repositorio

```powershell
git clone https://github.com/Nabsolem/mcp-pr-test.git
cd mcp-pr-test
```

### Crear el entorno virtual

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Instalar dependencias

```powershell
python -m pip install -r requirements.txt
```

## 8. Configuración

Cada usuario debe configurar sus propias credenciales y el repositorio sobre el que desea trabajar.

Crear un archivo `.env` en la raíz del proyecto:

```dotenv
GITHUB_TOKEN=tu_token_github
GITHUB_OWNER=tu_usuario
GITHUB_REPO=tu_repositorio

TEAMS_WEBHOOK_URL=tu_webhook_teams
TEAMS_MOCK=true
```

### GitHub

Es necesario generar un token de acceso personal con permisos sobre el repositorio seleccionado.

Permisos recomendados:

- Contents: lectura.
- Pull requests: lectura y escritura.
- Metadata: lectura.

### Microsoft Teams

La configuración depende del entorno Microsoft 365 y de los permisos de cada usuario.

El servidor permite validar localmente la generación de notificaciones mediante `TEAMS_MOCK=true`.

La publicación real en Teams requiere implementar la autenticación y el formato de mensaje exigidos por el Workflow configurado.

Las credenciales deben almacenarse en `.env` y mantenerse fuera del repositorio.

## 9. Ejecución

Para ejecutar la integración:

```powershell
python client.py
```

El cliente inicia ambos servidores MCP y coordina las operaciones.

Antes de ejecutarlo, deben adaptarse las ramas configuradas en `client.py` al repositorio del usuario. Las ramas deben existir y contener diferencias para crear una nueva Pull Request.

### Pruebas individuales

Servidor GitHub:

```powershell
fastmcp dev inspector github_mcp/server.py
```

Servidor Teams:

```powershell
fastmcp dev inspector teams_mcp/server.py
```

MCP Inspector permite consultar y ejecutar las herramientas disponibles en cada servidor.

## 10. Prueba de integración

Se ha validado la comunicación entre ambos servidores MCP mediante una ejecución desde el cliente Python.

Durante la prueba:

1. Se estableció conexión con ambos servidores.
2. Se creó una Pull Request real en GitHub.
3. Se recuperaron los datos de la PR.
4. Se transmitió la información al MCP de Teams.
5. Se generó la notificación correspondiente en modo de pruebas.

**Pull Request creada:**

[PR #2 — Integración GitHub MCP + Teams MCP](https://github.com/Nabsolem/mcp-pr-test/pull/2)

Esta prueba permitió comprobar el funcionamiento conjunto de las herramientas MCP.

## 11. Posibles ampliaciones

La arquitectura permite incorporar nuevas funcionalidades, como:

- Notificaciones de solicitudes de revisión.
- Integración con GitLab y Merge Requests.
- Selección dinámica de repositorios y ramas.
- Publicación autenticada de mensajes en Microsoft Teams.
- Integración con asistentes de IA compatibles con MCP.
- Gestión de duplicados y reintentos.

## 12. Conclusión

El proyecto parte de una necesidad real de comunicación entre herramientas de desarrollo y colaboración.

Mediante dos servidores MCP independientes se ha conseguido conectar la creación de Pull Requests en GitHub con el procesamiento de la información necesaria para notificar al equipo.

La solución demuestra cómo utilizar MCP para coordinar herramientas de distintos servicios y establece una base reutilizable para futuras integraciones con inteligencia artificial.
