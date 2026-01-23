# Guía de Instalación - Sistema Guardian

Esta guía te llevará paso a paso a través de la instalación y configuración del Sistema Guardian en tu entorno local.

## Requisitos Previos

### Software Requerido

1. **Python 3.11 o superior**
   ```bash
   python --version
   # Debe mostrar Python 3.11.x o superior
   ```

2. **PostgreSQL 14 o superior**
   ```bash
   psql --version
   # Debe mostrar PostgreSQL 14.x o superior
   ```

3. **Git**
   ```bash
   git --version
   ```

4. **pip y virtualenv**
   ```bash
   pip --version
   python -m venv --help
   ```

### Opcional (Recomendado)

5. **Docker y Docker Compose** (para instalación simplificada)
   ```bash
   docker --version
   docker-compose --version
   ```

6. **Redis** (para tareas asíncronas)
   ```bash
   redis-server --version
   ```

## Instalación con Docker (Recomendado)

### Paso 1: Clonar el Repositorio

```bash
git clone https://github.com/[usuario]/soporte-sistema-Guardian.git
cd soporte-sistema-Guardian
```

### Paso 2: Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar con tu editor preferido
nano .env
# o
code .env
```

**Variables importantes a configurar**:
```env
SECRET_KEY=genera-una-clave-secreta-aleatoria
DATABASE_URL=postgresql://guardian_user:guardian_pass@db:5432/guardian_db
MAIL_USERNAME=tu-email@gmail.com
MAIL_PASSWORD=tu-password-de-aplicacion
```

### Paso 3: Construir y Ejecutar Contenedores

```bash
# Construir imágenes
docker-compose build

# Iniciar servicios
docker-compose up -d

# Verificar que los servicios estén corriendo
docker-compose ps
```

Deberías ver:
```
Name                    Command               State           Ports
-----------------------------------------------------------------------------
guardian_web            python manage.py runserver  Up      0.0.0.0:5000->5000/tcp
guardian_db             docker-entrypoint.sh postgres  Up   0.0.0.0:5432->5432/tcp
guardian_redis          docker-entrypoint.sh redis  Up      0.0.0.0:6379->6379/tcp
guardian_celery_worker  celery -A src.celery_app...  Up
guardian_celery_beat    celery -A src.celery_app...  Up
```

### Paso 4: Inicializar Base de Datos

```bash
# Ejecutar migraciones
docker-compose exec web python manage.py db upgrade

# Crear datos iniciales (opcional)
docker-compose exec web python scripts/seed_data.py
```

### Paso 5: Acceder a la Aplicación

Abre tu navegador en: `http://localhost:5000`

**Credenciales por defecto** (si ejecutaste seed_data.py):
- **Admin**: admin@guardian.com / Admin123!
- **Técnico**: tecnico@guardian.com / Tecnico123!
- **Usuario**: usuario@guardian.com / Usuario123!

### Comandos Útiles de Docker

```bash
# Ver logs
docker-compose logs -f web

# Detener servicios
docker-compose down

# Reiniciar servicios
docker-compose restart

# Ejecutar comandos dentro del contenedor
docker-compose exec web bash

# Limpiar todo (¡cuidado! borra la BD)
docker-compose down -v
```

## Instalación Manual (Sin Docker)

### Paso 1: Clonar el Repositorio

```bash
git clone https://github.com/[usuario]/soporte-sistema-Guardian.git
cd soporte-sistema-Guardian
```

### Paso 2: Crear y Activar Entorno Virtual

**Linux/Mac**:
```bash
python -m venv venv
source venv/bin/activate
```

**Windows**:
```cmd
python -m venv venv
venv\Scripts\activate
```

Deberías ver `(venv)` en tu terminal.

### Paso 3: Instalar Dependencias

```bash
# Actualizar pip
pip install --upgrade pip

# Instalar dependencias de producción
pip install -r requirements.txt

# Instalar dependencias de desarrollo (opcional)
pip install -r requirements-dev.txt
```

### Paso 4: Configurar PostgreSQL

#### En Linux (Ubuntu/Debian)

```bash
# Instalar PostgreSQL
sudo apt update
sudo apt install postgresql postgresql-contrib

# Iniciar servicio
sudo systemctl start postgresql

# Acceder a PostgreSQL
sudo -u postgres psql

# En el prompt de PostgreSQL:
CREATE DATABASE guardian_db;
CREATE USER guardian_user WITH PASSWORD 'guardian_pass';
GRANT ALL PRIVILEGES ON DATABASE guardian_db TO guardian_user;
\q
```

#### En Mac (con Homebrew)

```bash
# Instalar PostgreSQL
brew install postgresql

# Iniciar servicio
brew services start postgresql

# Crear base de datos
createdb guardian_db
```

#### En Windows

1. Descargar PostgreSQL desde: https://www.postgresql.org/download/windows/
2. Instalar usando el instalador
3. Abrir pgAdmin 4
4. Crear nueva base de datos: `guardian_db`
5. Crear nuevo usuario: `guardian_user` con password `guardian_pass`

### Paso 5: Configurar Redis (Opcional pero Recomendado)

#### En Linux (Ubuntu/Debian)

```bash
sudo apt install redis-server
sudo systemctl start redis
```

#### En Mac

```bash
brew install redis
brew services start redis
```

#### En Windows

1. Descargar desde: https://github.com/microsoftarchive/redis/releases
2. Extraer y ejecutar `redis-server.exe`

### Paso 6: Configurar Variables de Entorno

```bash
cp .env.example .env
```

Editar `.env` con tus configuraciones:

```env
FLASK_APP=src/app.py
FLASK_ENV=development
SECRET_KEY=tu-clave-secreta-aqui
DEBUG=True

DATABASE_URL=postgresql://guardian_user:guardian_pass@localhost:5432/guardian_db

REDIS_URL=redis://localhost:6379/0

MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=tu-email@gmail.com
MAIL_PASSWORD=tu-password-de-aplicacion
```

**Generar clave secreta**:
```python
python -c "import secrets; print(secrets.token_hex(32))"
```

### Paso 7: Configurar Email (Gmail)

1. Habilitar "Verificación en dos pasos" en tu cuenta de Gmail
2. Generar "Contraseña de aplicación":
   - Ir a: https://myaccount.google.com/security
   - "Contraseñas de aplicaciones"
   - Seleccionar "Correo" y "Otro (nombre personalizado)"
   - Copiar la contraseña generada a `MAIL_PASSWORD` en `.env`

### Paso 8: Inicializar Base de Datos

```bash
# Crear directorio de migraciones
flask db init

# Crear migración inicial
flask db migrate -m "Initial migration"

# Aplicar migraciones
flask db upgrade
```

### Paso 9: Crear Usuario Administrador

```bash
python scripts/create_admin.py
```

O manualmente en Python:

```python
python
>>> from src.app import create_app, db
>>> from src.models.user import User
>>> app = create_app()
>>> with app.app_context():
...     admin = User(
...         username='admin',
...         email='admin@guardian.com',
...         role='admin'
...     )
...     admin.set_password('Admin123!')
...     db.session.add(admin)
...     db.session.commit()
...     print(f"Admin creado: {admin.email}")
```

### Paso 10: Ejecutar la Aplicación

**Terminal 1 - Servidor Web**:
```bash
flask run
# o
python manage.py runserver
```

**Terminal 2 - Celery Worker** (opcional):
```bash
celery -A src.celery_app worker --loglevel=info
```

**Terminal 3 - Celery Beat** (opcional):
```bash
celery -A src.celery_app beat --loglevel=info
```

### Paso 11: Acceder a la Aplicación

Abre tu navegador en: `http://localhost:5000`

## Verificación de Instalación

### Comprobar que Todo Funciona

```bash
# Ejecutar tests
pytest

# Con cobertura
pytest --cov=src tests/

# Verificar estilo de código
flake8 src/
black src/ --check
```

### Endpoints de Salud

```bash
# Verificar estado de la aplicación
curl http://localhost:5000/api/health

# Verificar conexión a BD
curl http://localhost:5000/api/health/db

# Verificar conexión a Redis
curl http://localhost:5000/api/health/redis
```

## Problemas Comunes

### Error: "psycopg2 installation failed"

**Solución Linux**:
```bash
sudo apt-get install libpq-dev python3-dev
pip install psycopg2-binary
```

**Solución Mac**:
```bash
brew install postgresql
pip install psycopg2-binary
```

### Error: "Permission denied" al crear base de datos

**Solución**:
```bash
sudo -u postgres psql
ALTER USER guardian_user CREATEDB;
```

### Error: "Redis connection refused"

**Solución**:
```bash
# Verificar que Redis esté corriendo
redis-cli ping
# Debe responder "PONG"

# Si no está corriendo:
sudo systemctl start redis  # Linux
brew services start redis   # Mac
```

### Error: "SMTP Authentication Error" (Email)

**Solución**:
1. Verifica que uses "Contraseña de aplicación" de Gmail, no tu contraseña normal
2. Asegúrate de tener habilitada la verificación en dos pasos
3. Verifica que `MAIL_USE_TLS=True` en `.env`

### Puerto 5000 ya en uso

**Solución**:
```bash
# Cambiar puerto en .env o al ejecutar:
flask run --port 5001
```

## Datos de Prueba

Para cargar datos de prueba:

```bash
python scripts/seed_data.py
```

Esto creará:
- 3 usuarios (admin, técnico, usuario normal)
- 20 tickets de ejemplo
- Comentarios y adjuntos de prueba

## Configuración de Desarrollo

### Pre-commit Hooks

```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files
```

### Variables de Entorno de Desarrollo

```env
FLASK_ENV=development
DEBUG=True
SQLALCHEMY_ECHO=True  # Ver queries SQL
LOG_LEVEL=DEBUG
```

## Próximos Pasos

1. Lee la [Guía de Contribución](CONTRIBUTING.md)
2. Revisa la [Arquitectura del Sistema](ARQUITECTURA.md)
3. Explora la [Documentación de API](API.md)
4. Únete a nuestro canal de desarrollo

## Soporte

Si encuentras problemas durante la instalación:

1. Revisa los [Issues](../../issues) existentes
2. Crea un nuevo issue con:
   - Sistema operativo y versión
   - Versión de Python
   - Logs de error completos
   - Pasos para reproducir

## Recursos Adicionales

- [Documentación de Flask](https://flask.palletsprojects.com/)
- [Documentación de PostgreSQL](https://www.postgresql.org/docs/)
- [Documentación de Docker](https://docs.docker.com/)
- [Tutoriales de Python](https://docs.python.org/3/tutorial/)

---

¡Felicitaciones! 🎉 Ya tienes el Sistema Guardian funcionando en tu máquina local.
