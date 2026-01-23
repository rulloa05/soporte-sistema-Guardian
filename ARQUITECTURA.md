# Estructura del Proyecto - Sistema Guardian

Esta es la estructura completa de directorios y archivos que debes crear en tu repositorio de GitHub.

## Estructura de Directorios

```
soporte-sistema-Guardian/
│
├── .github/                          # Configuración de GitHub
│   ├── workflows/                    # GitHub Actions CI/CD
│   │   ├── tests.yml                # Workflow para ejecutar tests
│   │   ├── lint.yml                 # Workflow para linting
│   │   └── deploy.yml               # Workflow para deployment
│   │
│   ├── ISSUE_TEMPLATE/               # Plantillas de issues
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   │
│   └── PULL_REQUEST_TEMPLATE.md      # Plantilla de pull requests
│
├── src/                              # Código fuente principal
│   ├── __init__.py
│   ├── app.py                        # Aplicación Flask principal
│   ├── config.py                     # Configuración central
│   │
│   ├── models/                       # Modelos de base de datos
│   │   ├── __init__.py
│   │   ├── user.py                  # Modelo de Usuario
│   │   ├── ticket.py                # Modelo de Ticket
│   │   ├── comment.py               # Modelo de Comentario
│   │   └── attachment.py            # Modelo de Adjunto
│   │
│   ├── routes/                       # Rutas/Controllers
│   │   ├── __init__.py
│   │   ├── auth.py                  # Rutas de autenticación
│   │   ├── tickets.py               # Rutas de tickets
│   │   ├── users.py                 # Rutas de usuarios
│   │   ├── admin.py                 # Rutas de administración
│   │   │
│   │   └── api/                     # API REST
│   │       ├── __init__.py
│   │       ├── auth.py
│   │       ├── tickets.py
│   │       ├── users.py
│   │       └── stats.py
│   │
│   ├── services/                     # Lógica de negocio
│   │   ├── __init__.py
│   │   ├── ticket_service.py        # Servicio de tickets
│   │   ├── assignment_service.py    # Servicio de asignación
│   │   ├── notification_service.py  # Servicio de notificaciones
│   │   ├── report_service.py        # Servicio de reportes
│   │   └── sla_service.py           # Servicio de SLA
│   │
│   ├── validators/                   # Validadores y forms
│   │   ├── __init__.py
│   │   ├── auth_forms.py
│   │   ├── ticket_forms.py
│   │   └── user_forms.py
│   │
│   ├── utils/                        # Utilidades
│   │   ├── __init__.py
│   │   ├── decorators.py            # Decoradores personalizados
│   │   ├── helpers.py               # Funciones auxiliares
│   │   ├── constants.py             # Constantes
│   │   └── validators.py            # Validadores custom
│   │
│   ├── tasks/                        # Tareas de Celery
│   │   ├── __init__.py
│   │   ├── email_tasks.py
│   │   ├── sla_tasks.py
│   │   └── report_tasks.py
│   │
│   ├── views/                        # Templates HTML
│   │   ├── base.html                # Template base
│   │   ├── layout.html              # Layout principal
│   │   │
│   │   ├── auth/                    # Templates de autenticación
│   │   │   ├── login.html
│   │   │   ├── register.html
│   │   │   └── reset_password.html
│   │   │
│   │   ├── tickets/                 # Templates de tickets
│   │   │   ├── list.html
│   │   │   ├── detail.html
│   │   │   ├── create.html
│   │   │   └── edit.html
│   │   │
│   │   ├── dashboard/               # Templates de dashboard
│   │   │   ├── user.html
│   │   │   ├── technician.html
│   │   │   └── admin.html
│   │   │
│   │   └── components/              # Componentes reutilizables
│   │       ├── navbar.html
│   │       ├── sidebar.html
│   │       ├── ticket_card.html
│   │       └── pagination.html
│   │
│   └── static/                       # Archivos estáticos
│       ├── css/
│       │   ├── main.css
│       │   ├── dashboard.css
│       │   └── tickets.css
│       │
│       ├── js/
│       │   ├── main.js
│       │   ├── tickets.js
│       │   └── notifications.js
│       │
│       └── img/
│           ├── logo.png
│           └── favicon.ico
│
├── docs/                             # Documentación
│   ├── casos_de_uso/                # Casos de uso
│   │   ├── CU-001-Crear-Ticket.md
│   │   ├── CU-002-Gestionar-Ticket.md
│   │   ├── CU-003-Dashboard-Admin.md
│   │   └── CU-004-Reportes.md
│   │
│   ├── diagramas/                   # Diagramas UML y arquitectura
│   │   ├── diagrama_clases.png
│   │   ├── diagrama_casos_uso.png
│   │   ├── diagrama_secuencia.png
│   │   └── arquitectura.png
│   │
│   ├── manual_usuario/              # Manual para usuarios
│   │   ├── inicio.md
│   │   ├── crear_ticket.md
│   │   └── seguimiento.md
│   │
│   └── manual_tecnico/              # Manual técnico
│       ├── instalacion.md
│       ├── configuracion.md
│       └── mantenimiento.md
│
├── tests/                            # Pruebas
│   ├── __init__.py
│   ├── conftest.py                  # Configuración de pytest
│   │
│   ├── unit/                        # Pruebas unitarias
│   │   ├── __init__.py
│   │   ├── test_models.py
│   │   ├── test_services.py
│   │   └── test_validators.py
│   │
│   ├── integration/                 # Pruebas de integración
│   │   ├── __init__.py
│   │   ├── test_ticket_flow.py
│   │   └── test_api.py
│   │
│   └── fixtures/                    # Datos de prueba
│       ├── __init__.py
│       ├── users.py
│       └── tickets.py
│
├── config/                           # Archivos de configuración
│   ├── __init__.py
│   ├── development.py               # Config de desarrollo
│   ├── production.py                # Config de producción
│   └── testing.py                   # Config de pruebas
│
├── migrations/                       # Migraciones de base de datos
│   └── versions/                    # Versiones de migraciones
│       └── (archivos generados automáticamente)
│
├── scripts/                          # Scripts de utilidad
│   ├── create_admin.py              # Crear usuario admin
│   ├── seed_data.py                 # Datos de prueba
│   ├── backup_db.py                 # Backup de base de datos
│   └── send_report.py               # Enviar reportes
│
├── logs/                             # Archivos de logs
│   ├── guardian.log
│   └── error.log
│
├── media/                            # Archivos subidos por usuarios
│   ├── uploads/
│   │   └── tickets/
│   └── temp/
│
├── .github/                          # Configuración de GitHub
├── .gitignore                       # Archivos ignorados por Git
├── .env.example                     # Ejemplo de variables de entorno
├── .pre-commit-config.yaml          # Configuración de pre-commit hooks
│
├── requirements.txt                 # Dependencias de Python
├── requirements-dev.txt             # Dependencias de desarrollo
│
├── docker-compose.yml               # Configuración de Docker Compose
├── Dockerfile                       # Dockerfile para la aplicación
│
├── manage.py                        # Script de gestión
├── pytest.ini                       # Configuración de pytest
├── setup.py                         # Setup del paquete Python
│
├── README.md                        # Documentación principal
├── CONTRIBUTING.md                  # Guía de contribución
├── LICENSE                          # Licencia MIT
├── CHANGELOG.md                     # Registro de cambios
├── ARQUITECTURA.md                  # Documentación de arquitectura
├── API.md                           # Documentación de API
├── INSTALACION.md                   # Guía de instalación
└── ESTRUCTURA.md                    # Este archivo
```

## Archivos Raíz Importantes

### Archivos de Configuración

| Archivo | Descripción |
|---------|-------------|
| `.gitignore` | Especifica archivos que Git debe ignorar |
| `.env.example` | Ejemplo de variables de entorno |
| `.pre-commit-config.yaml` | Configuración de hooks de pre-commit |
| `docker-compose.yml` | Configuración de servicios Docker |
| `Dockerfile` | Instrucciones para construir imagen Docker |
| `requirements.txt` | Dependencias de Python para producción |
| `requirements-dev.txt` | Dependencias de desarrollo |
| `pytest.ini` | Configuración de pytest |

### Archivos de Documentación

| Archivo | Descripción |
|---------|-------------|
| `README.md` | Documentación principal del proyecto |
| `CONTRIBUTING.md` | Guía para contribuidores |
| `LICENSE` | Licencia MIT del proyecto |
| `CHANGELOG.md` | Historial de cambios |
| `ARQUITECTURA.md` | Documentación técnica de arquitectura |
| `API.md` | Documentación de la API REST |
| `INSTALACION.md` | Guía detallada de instalación |
| `ESTRUCTURA.md` | Estructura de directorios (este archivo) |

### Scripts de Gestión

| Archivo | Descripción |
|---------|-------------|
| `manage.py` | Script principal de gestión Flask |
| `setup.py` | Configuración del paquete Python |

## Directorios Principales

### `/src` - Código Fuente
Contiene todo el código de la aplicación organizado en módulos:
- **models**: Entidades de base de datos
- **routes**: Endpoints y controllers
- **services**: Lógica de negocio
- **validators**: Validación de formularios
- **utils**: Funciones auxiliares
- **tasks**: Tareas asíncronas
- **views**: Templates HTML
- **static**: CSS, JavaScript, imágenes

### `/docs` - Documentación
Documentación completa del proyecto:
- **casos_de_uso**: Especificaciones detalladas
- **diagramas**: UML y arquitectura visual
- **manual_usuario**: Guías para usuarios finales
- **manual_tecnico**: Documentación para desarrolladores

### `/tests` - Pruebas
Suite completa de pruebas:
- **unit**: Pruebas de componentes individuales
- **integration**: Pruebas de flujos completos
- **fixtures**: Datos de prueba

### `/config` - Configuración
Archivos de configuración por entorno:
- `development.py`: Configuración de desarrollo
- `production.py`: Configuración de producción
- `testing.py`: Configuración de pruebas

### `/scripts` - Scripts
Utilidades y scripts de mantenimiento:
- Creación de usuarios admin
- Población de datos de prueba
- Backup de base de datos
- Generación de reportes

## Orden de Creación Recomendado

Para crear el proyecto desde cero, sigue este orden:

1. **Estructura básica**
   ```bash
   mkdir -p src/{models,routes,services,validators,utils,tasks,views,static/{css,js,img}}
   mkdir -p docs/{casos_de_uso,diagramas,manual_usuario,manual_tecnico}
   mkdir -p tests/{unit,integration,fixtures}
   mkdir -p config scripts migrations logs media/{uploads,temp}
   ```

2. **Archivos raíz**
   - `.gitignore`
   - `.env.example`
   - `requirements.txt`
   - `docker-compose.yml`
   - `Dockerfile`
   - `README.md`
   - `LICENSE`

3. **Archivos de configuración**
   - `config/__init__.py`
   - `config/development.py`
   - `config/production.py`
   - `config/testing.py`

4. **Modelos** (empezar por los básicos)
   - `src/models/user.py`
   - `src/models/ticket.py`
   - `src/models/comment.py`
   - `src/models/attachment.py`

5. **Rutas y Servicios**
   - `src/routes/auth.py`
   - `src/routes/tickets.py`
   - `src/services/ticket_service.py`
   - `src/services/notification_service.py`

6. **Tests**
   - `tests/conftest.py`
   - `tests/unit/test_models.py`
   - `tests/integration/test_ticket_flow.py`

## Archivos que NO Debes Subir a Git

Estos archivos están en `.gitignore`:
- `.env` (contiene secretos)
- `venv/` (entorno virtual)
- `__pycache__/` (archivos compilados)
- `*.pyc` (bytecode Python)
- `logs/*.log` (archivos de logs)
- `media/uploads/` (archivos subidos)
- `.DS_Store` (archivos de Mac)

## Verificación de Estructura

Para verificar que tu estructura esté correcta, puedes usar:

```bash
# En Linux/Mac
tree -L 3 -I '__pycache__|*.pyc|venv|node_modules'

# O crear un script simple
find . -type d -not -path '*/\.*' | sort
```

## Notas Importantes

1. **Todos los directorios Python deben tener `__init__.py`**
   ```bash
   find src tests config -type d -exec touch {}/__init__.py \;
   ```

2. **Permisos de archivos**
   ```bash
   chmod +x scripts/*.py
   chmod +x manage.py
   ```

3. **Creación de directorios vacíos en Git**
   - Git no trackea directorios vacíos
   - Agrega un archivo `.gitkeep` en directorios vacíos:
   ```bash
   touch logs/.gitkeep media/.gitkeep
   ```

## Referencias

- Esta estructura sigue las mejores prácticas de Flask
- Separación clara de responsabilidades
- Fácil navegación y mantenimiento
- Preparada para escalar

---

Para cualquier pregunta sobre la estructura, consulta:
- [ARQUITECTURA.md](ARQUITECTURA.md) - Para entender el diseño
- [CONTRIBUTING.md](CONTRIBUTING.md) - Para guías de desarrollo
- [README.md](README.md) - Para información general
