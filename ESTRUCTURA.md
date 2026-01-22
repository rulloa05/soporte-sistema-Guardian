# Arquitectura del Sistema Guardian

## Visión General

Sistema Guardian es una aplicación web de tres capas que sigue el patrón MVC (Model-View-Controller) construida con Flask. El sistema está diseñado para ser escalable, mantenible y seguir las mejores prácticas de desarrollo de software.

## Arquitectura de Alto Nivel

```
┌─────────────────────────────────────────────────────────────┐
│                      CAPA DE PRESENTACIÓN                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  Templates   │  │   Frontend   │  │     API      │      │
│  │   (Jinja2)   │  │  (HTML/CSS/  │  │   REST/JSON  │      │
│  │              │  │  JavaScript) │  │              │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                             ↕
┌─────────────────────────────────────────────────────────────┐
│                     CAPA DE APLICACIÓN                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Controllers  │  │   Services   │  │  Validators  │      │
│  │   (Routes)   │  │   (Logic)    │  │   (Forms)    │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │ Middlewares  │  │    Utils     │  │    Tasks     │      │
│  │              │  │              │  │   (Celery)   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
                             ↕
┌─────────────────────────────────────────────────────────────┐
│                      CAPA DE DATOS                           │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Models     │  │     ORM      │  │   Database   │      │
│  │  (Entities)  │  │ (SQLAlchemy) │  │ (PostgreSQL) │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

## Componentes Principales

### 1. Capa de Presentación

#### Templates (Jinja2)
- **Ubicación**: `src/views/`
- **Responsabilidad**: Renderizar HTML dinámico
- **Características**:
  - Herencia de templates
  - Macros reutilizables
  - Filtros personalizados

#### API REST
- **Ubicación**: `src/routes/api/`
- **Responsabilidad**: Endpoints para consumo externo
- **Formato**: JSON
- **Autenticación**: JWT

### 2. Capa de Aplicación

#### Controllers/Routes
- **Ubicación**: `src/routes/`
- **Responsabilidad**: Manejar requests HTTP
- **Estructura**:
  ```
  routes/
  ├── auth.py          # Autenticación y registro
  ├── tickets.py       # Gestión de tickets
  ├── users.py         # Gestión de usuarios
  ├── admin.py         # Panel de administración
  └── api/             # Endpoints REST
  ```

#### Services
- **Ubicación**: `src/services/`
- **Responsabilidad**: Lógica de negocio
- **Principio**: Single Responsibility
- **Ejemplos**:
  - `TicketService`: Operaciones CRUD de tickets
  - `AssignmentService`: Asignación inteligente
  - `NotificationService`: Gestión de notificaciones
  - `ReportService`: Generación de reportes

#### Validators
- **Ubicación**: `src/validators/`
- **Responsabilidad**: Validación de datos
- **Librería**: WTForms
- **Tipos**:
  - Validadores de formularios
  - Validadores de API
  - Validadores personalizados

### 3. Capa de Datos

#### Models
- **Ubicación**: `src/models/`
- **Responsabilidad**: Definición de entidades
- **ORM**: SQLAlchemy
- **Principales entidades**:
  ```python
  # User
  - id, username, email, password_hash
  - role (admin, técnico, usuario)
  - created_at, updated_at
  
  # Ticket
  - id, title, description, status
  - priority, category
  - user_id (creador), assigned_to (técnico)
  - created_at, updated_at, closed_at
  
  # Comment
  - id, ticket_id, user_id
  - content, is_internal
  - created_at
  
  # Attachment
  - id, ticket_id, filename, filepath
  - size, mime_type
  - uploaded_at
  ```

#### Relaciones
```python
User ──< Ticket (como creador)
User ──< Ticket (como técnico asignado)
Ticket ──< Comment
Ticket ──< Attachment
User ──< Comment
```

## Patrones de Diseño

### 1. Repository Pattern
Abstrae el acceso a datos:

```python
class TicketRepository:
    def get_by_id(self, ticket_id):
        pass
    
    def get_all(self, filters=None):
        pass
    
    def create(self, ticket_data):
        pass
    
    def update(self, ticket_id, ticket_data):
        pass
```

### 2. Service Layer Pattern
Encapsula la lógica de negocio:

```python
class TicketService:
    def __init__(self, ticket_repo, notification_service):
        self.ticket_repo = ticket_repo
        self.notification_service = notification_service
    
    def create_ticket(self, ticket_data, user):
        # Validación
        # Creación
        # Asignación
        # Notificación
        pass
```

### 3. Factory Pattern
Para creación de objetos complejos:

```python
class NotificationFactory:
    @staticmethod
    def create(notification_type, **kwargs):
        if notification_type == "email":
            return EmailNotification(**kwargs)
        elif notification_type == "sms":
            return SMSNotification(**kwargs)
```

### 4. Strategy Pattern
Para algoritmos intercambiables:

```python
class AssignmentStrategy:
    def assign(self, ticket):
        pass

class RoundRobinAssignment(AssignmentStrategy):
    def assign(self, ticket):
        # Implementación Round Robin
        pass

class SkillBasedAssignment(AssignmentStrategy):
    def assign(self, ticket):
        # Implementación basada en habilidades
        pass
```

## Flujo de Datos

### Creación de Ticket

```
Usuario → Form → Validación → Controller → Service → Repository → Database
                                    ↓
                              Notification Service
                                    ↓
                              Email Queue (Celery)
```

### Gestión de Ticket

```
Técnico → Action → Controller → Service → Repository → Database
                                    ↓
                              State Machine
                                    ↓
                              Notification Service
```

## Seguridad

### Autenticación
- **Método**: Session-based con Flask-Login
- **Almacenamiento**: Cookies HTTP-only
- **Duración**: Configurable (default 1 hora)

### Autorización
- **Modelo**: Role-Based Access Control (RBAC)
- **Roles**:
  - **Admin**: Acceso completo
  - **Técnico**: Gestión de tickets asignados
  - **Usuario**: Crear y ver propios tickets

### Protección
- **CSRF**: Tokens con Flask-WTF
- **XSS**: Escape automático en templates
- **SQL Injection**: ORM previene (SQLAlchemy)
- **Rate Limiting**: Flask-Limiter
- **Password Hashing**: Bcrypt

## Base de Datos

### Esquema

```sql
-- Tabla Users
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(80) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Tickets
CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    status VARCHAR(20) NOT NULL,
    priority INTEGER NOT NULL,
    category VARCHAR(50) NOT NULL,
    user_id INTEGER REFERENCES users(id),
    assigned_to INTEGER REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    closed_at TIMESTAMP
);

-- Tabla Comments
CREATE TABLE comments (
    id SERIAL PRIMARY KEY,
    ticket_id INTEGER REFERENCES tickets(id),
    user_id INTEGER REFERENCES users(id),
    content TEXT NOT NULL,
    is_internal BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tabla Attachments
CREATE TABLE attachments (
    id SERIAL PRIMARY KEY,
    ticket_id INTEGER REFERENCES tickets(id),
    filename VARCHAR(255) NOT NULL,
    filepath VARCHAR(512) NOT NULL,
    size INTEGER NOT NULL,
    mime_type VARCHAR(100),
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices
CREATE INDEX idx_tickets_user_id ON tickets(user_id);
CREATE INDEX idx_tickets_assigned_to ON tickets(assigned_to);
CREATE INDEX idx_tickets_status ON tickets(status);
CREATE INDEX idx_comments_ticket_id ON comments(ticket_id);
CREATE INDEX idx_attachments_ticket_id ON attachments(ticket_id);
```

## Sistema de Tareas Asíncronas

### Celery + Redis

**Tareas programadas**:
- Envío de notificaciones por email
- Cierre automático de tickets resueltos
- Generación de reportes periódicos
- Verificación de SLA

**Configuración**:
```python
# src/celery_app.py
from celery import Celery
from celery.schedules import crontab

celery = Celery('guardian')

celery.conf.beat_schedule = {
    'check-sla-violations': {
        'task': 'src.tasks.check_sla',
        'schedule': crontab(minute='*/15'),  # Cada 15 minutos
    },
    'auto-close-resolved': {
        'task': 'src.tasks.auto_close',
        'schedule': crontab(hour='2'),  # Diariamente a las 2 AM
    },
}
```

## Escalabilidad

### Horizontal
- Múltiples instancias de la aplicación web
- Load balancer (nginx/HAProxy)
- Sesiones en Redis (stateless)

### Vertical
- Optimización de queries
- Índices en base de datos
- Caché con Redis
- CDN para archivos estáticos

### Consideraciones
- Database connection pooling
- Lazy loading de relaciones
- Paginación de resultados
- Compresión de respuestas

## Monitoreo y Logs

### Logs
- **Nivel**: INFO en producción, DEBUG en desarrollo
- **Formato**: JSON structured logging
- **Rotación**: Diaria, máximo 10MB por archivo
- **Ubicación**: `logs/`

### Métricas
- Tiempo de respuesta por endpoint
- Tasa de creación de tickets
- Tiempo promedio de resolución
- Uso de recursos (CPU, memoria)

## Deployment

### Desarrollo
```bash
docker-compose up
```

### Producción
- **Servidor**: Gunicorn + nginx
- **Base de datos**: PostgreSQL (RDS en AWS)
- **Cache**: Redis (ElastiCache en AWS)
- **Archivos**: S3
- **CI/CD**: GitHub Actions

## Consideraciones Futuras

### Microservicios
Posible división en:
- Servicio de autenticación
- Servicio de tickets
- Servicio de notificaciones
- Servicio de reportes

### API Gateway
- Rate limiting centralizado
- Autenticación unificada
- Enrutamiento inteligente

### Event-Driven Architecture
- Message queue (RabbitMQ/Kafka)
- Event sourcing
- CQRS pattern

## Referencias

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://www.sqlalchemy.org/)
- [Celery Documentation](https://docs.celeryproject.org/)
- [Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html)
