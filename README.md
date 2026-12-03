# GitHub & Teams MCP

**Integración de GitHub y Microsoft Teams mediante Model Context Protocol (MCP), Python y FastMCP.**

## 1. Descripción

Este proyecto surge de una necesidad habitual en los equipos de desarrollo: cuando se crea una Pull Request en GitHub, es necesario comunicarlo al equipo para que pueda revisarla.

Normalmente, esto implica realizar dos acciones independientes: crear la PR en GitHub y compartir posteriormente su información en Microsoft Teams.

El objetivo es conectar ambas operaciones mediante MCP, evitando tener que trasladar manualmente los datos entre herramientas.

## 2. ¿Por qué MCP?

MCP (Model Context Protocol) permite exponer funcionalidades de distintas aplicaciones como herramientas que pueden ser utilizadas por un cliente compatible.

En este proyecto se ha optado por desarrollar dos servidores MCP independientes:

- **GitHub MCP:** gestiona las operaciones relacionadas con las Pull Requests.
- **Teams MCP:** procesa la información necesaria para comunicar las PR al equipo.

Esta separación permite que cada servidor tenga una responsabilidad concreta y que ambas herramientas puedan utilizarse conjuntamente.

Además, facilita su integración con asistentes de inteligencia artificial capaces de utilizar herramientas MCP.

## 3. Funcionamiento

El proceso sigue esta secuencia:

1. Se solicita la creación de una Pull Request.
2. El MCP de GitHub realiza la operación mediante la API de GitHub.
3. GitHub devuelve la información de la PR creada.
4. El cliente MCP recoge esos datos y los transmite al MCP de Teams.
5. El MCP de Teams prepara la notificación con el título, autor, repositorio y enlace de la PR.

### Arquitectura

```text
              Cliente MCP
                   |
                   v
              MCP GitHub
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
               MCP Teams
                   |
                   v
          Notificación de PR
```

El cliente es el encargado de coordinar las operaciones entre ambos servidores.

## 4. Funcionalidades

### GitHub MCP

Herramientas disponibles:

**`listar_pull_requests()`**

Consulta las Pull Requests abiertas del repositorio configurado.

**`crear_pull_request()`**

Crea una Pull Request indicando el título, descripción, rama de origen y rama de destino.

La herramienta devuelve los datos de la PR creada, incluyendo su identificador y enlace.

### Teams MCP

Herramienta disponible:

**`notificar_pull_request()`**

Recibe la información de una Pull Request y prepara un mensaje con los datos necesarios para comunicarla al equipo.

Incluye un modo de pruebas que permite validar las notificaciones localmente. La publicación real requiere configurar la autenticación correspondiente de Microsoft Teams.

### Cliente MCP

El cliente Python conecta ambos servidores y coordina sus herramientas mediante el protocolo MCP.

## 5. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python 3.13 | Desarrollo |
| FastMCP | Servidores y cliente MCP |
| HTTPX | Comunicación con APIs |
| GitHub REST API | Gestión de Pull Requests |
| Microsoft Teams Workflows | Integración de notificaciones |
| python-dotenv | Configuración por entorno |
| Git | Control de versiones |
| Visual Studio Code | Entorno de desarrollo |

## 6. Estructura del proyecto

```text
mcp-pr-test/
├── github_mcp/
│   └── server.py
├── teams_mcp/
│   └── server.py
├── client.py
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
python -m pip install fastmcp httpx python-dotenv
```

## 8. Configuración por usuario

Cada usuario debe configurar sus propias credenciales y el repositorio con el que desea trabajar.

Crear un archivo `.env` en la raíz del proyecto:

```dotenv
# GitHub
GITHUB_TOKEN=tu_token_github
GITHUB_OWNER=tu_usuario
GITHUB_REPO=tu_repositorio

# Teams
TEAMS_WEBHOOK_URL=tu_webhook
TEAMS_MOCK=true
```

### GitHub

Es necesario generar un token personal de GitHub con acceso al repositorio seleccionado.

Permisos recomendados:

- Contents: lectura.
- Pull requests: lectura y escritura.
- Metadata: lectura.

### Microsoft Teams

La configuración de Teams depende de los permisos y políticas de Microsoft 365 de cada usuario.

Para validar las notificaciones localmente, se utiliza:

```dotenv
TEAMS_MOCK=true
```

El envío real a Teams requiere implementar la autenticación y el formato de mensaje admitidos por el Workflow configurado.

**Seguridad:** las credenciales se almacenan en `.env`, que debe permanecer excluido del repositorio mediante `.gitignore`.

## 9. Ejecución

Desde la raíz del proyecto:

```powershell
python client.py
```

El cliente inicia los dos servidores MCP y ejecuta la integración.

Antes de realizar la prueba, es necesario adaptar en `client.py` las ramas de origen y destino al repositorio utilizado. Ambas deben existir y contener diferencias para crear una nueva PR.

### Probar los servidores individualmente

**GitHub MCP**

```powershell
fastmcp dev inspector github_mcp/server.py
```

**Teams MCP**

```powershell
fastmcp dev inspector teams_mcp/server.py
```

MCP Inspector permite consultar y ejecutar las herramientas disponibles en cada servidor.

## 10. Prueba de integración

Se ha comprobado el funcionamiento conjunto de ambos servidores mediante una ejecución desde el cliente Python.

Durante la prueba:

- Se estableció conexión con ambos servidores MCP.
- Se creó una Pull Request real en GitHub.
- Se recuperaron los datos de la PR creada.
- Se transmitió la información al MCP de Teams.
- Se generó correctamente la notificación en el entorno de pruebas.

**Pull Request utilizada para validar la integración:**

[PR #2 — Integración GitHub MCP + Teams MCP](https://github.com/Nabsolem/mcp-pr-test/pull/2)

## 11. Evolución

La arquitectura permite incorporar nuevas funcionalidades manteniendo la separación entre ambos servidores.

Entre las posibles ampliaciones se encuentran:

- Publicación autenticada de notificaciones en Microsoft Teams.
- Integración con ChatGPT u otros clientes MCP compatibles.
- Gestión de Merge Requests de GitLab.
- Notificaciones cuando se solicita una revisión.
- Selección dinámica de repositorios y ramas.
- Control de Pull Requests duplicadas.

## 12. Conclusión

El proyecto parte de una necesidad concreta: **facilitar la comunicación entre el desarrollo de código y el equipo encargado de revisar los cambios**.

Mediante dos servidores MCP independientes se han conectado las operaciones de GitHub con el procesamiento de notificaciones para Teams.

La prueba realizada demuestra que ambas herramientas pueden coordinarse mediante un cliente común, proporcionando una base para futuras automatizaciones e integraciones con inteligencia artificial.
