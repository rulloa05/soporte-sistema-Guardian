# API REST - Sistema Guardian

## Información General

**Base URL**: `http://localhost:5000/api/v1`

**Formato de Respuesta**: JSON

**Autenticación**: Bearer Token (JWT)

## Autenticación

Todas las peticiones a la API (excepto login y registro) requieren un token JWT en el header:

```
Authorization: Bearer <token>
```

### POST /auth/login
Autenticar usuario y obtener token JWT.

**Request Body**:
```json
{
  "email": "usuario@example.com",
  "password": "password123"
}
```

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": 1,
      "username": "usuario",
      "email": "usuario@example.com",
      "role": "user"
    }
  }
}
```

**Response Error (401)**:
```json
{
  "success": false,
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Email o contraseña incorrectos"
  }
}
```

### POST /auth/register
Registrar nuevo usuario.

**Request Body**:
```json
{
  "username": "nuevo_usuario",
  "email": "nuevo@example.com",
  "password": "Password123!",
  "password_confirm": "Password123!"
}
```

**Response Success (201)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": 5,
      "username": "nuevo_usuario",
      "email": "nuevo@example.com",
      "role": "user",
      "created_at": "2024-01-22T15:30:00Z"
    },
    "message": "Usuario creado exitosamente"
  }
}
```

### POST /auth/refresh
Refrescar token de acceso.

**Request Body**:
```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
}
```

## Tickets

### GET /tickets
Obtener lista de tickets.

**Query Parameters**:
- `page` (integer, default: 1): Número de página
- `per_page` (integer, default: 20): Elementos por página
- `status` (string, optional): Filtrar por estado
- `priority` (integer, optional): Filtrar por prioridad (1-4)
- `category` (string, optional): Filtrar por categoría
- `sort_by` (string, default: "created_at"): Campo para ordenar
- `sort_order` (string, default: "desc"): Orden (asc/desc)

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "tickets": [
      {
        "id": 123,
        "title": "Problema con impresora",
        "description": "No puedo imprimir documentos...",
        "status": "in_progress",
        "priority": 2,
        "category": "hardware",
        "user": {
          "id": 10,
          "username": "maria_garcia",
          "email": "m.garcia@example.com"
        },
        "assigned_to": {
          "id": 5,
          "username": "rafael_ulloa",
          "email": "r.ulloa@example.com"
        },
        "created_at": "2024-01-22T13:00:00Z",
        "updated_at": "2024-01-22T13:15:00Z",
        "closed_at": null,
        "comments_count": 2,
        "attachments_count": 1
      }
    ],
    "pagination": {
      "page": 1,
      "per_page": 20,
      "total": 45,
      "pages": 3
    }
  }
}
```

### GET /tickets/:id
Obtener detalle de un ticket específico.

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "ticket": {
      "id": 123,
      "title": "Problema con impresora",
      "description": "No puedo imprimir documentos...",
      "status": "in_progress",
      "priority": 2,
      "category": "hardware",
      "user": {
        "id": 10,
        "username": "maria_garcia",
        "email": "m.garcia@example.com"
      },
      "assigned_to": {
        "id": 5,
        "username": "rafael_ulloa",
        "email": "r.ulloa@example.com"
      },
      "created_at": "2024-01-22T13:00:00Z",
      "updated_at": "2024-01-22T13:15:00Z",
      "closed_at": null,
      "comments": [
        {
          "id": 1,
          "user": {
            "id": 5,
            "username": "rafael_ulloa"
          },
          "content": "Revisando el problema...",
          "is_internal": false,
          "created_at": "2024-01-22T13:05:00Z"
        }
      ],
      "attachments": [
        {
          "id": 1,
          "filename": "captura_error.png",
          "size": 245678,
          "mime_type": "image/png",
          "url": "/api/v1/attachments/1/download",
          "uploaded_at": "2024-01-22T13:00:00Z"
        }
      ]
    }
  }
}
```

**Response Error (404)**:
```json
{
  "success": false,
  "error": {
    "code": "TICKET_NOT_FOUND",
    "message": "El ticket con ID 123 no existe"
  }
}
```

### POST /tickets
Crear nuevo ticket.

**Request Body**:
```json
{
  "title": "No puedo acceder al sistema",
  "description": "Al intentar iniciar sesión aparece error de red...",
  "priority": 2,
  "category": "software"
}
```

**Request Body (con archivos)**:
```
Content-Type: multipart/form-data

title: "No puedo acceder al sistema"
description: "Al intentar iniciar sesión..."
priority: 2
category: "software"
files[]: [archivo1.png, archivo2.log]
```

**Response Success (201)**:
```json
{
  "success": true,
  "data": {
    "ticket": {
      "id": 124,
      "title": "No puedo acceder al sistema",
      "status": "open",
      "priority": 2,
      "category": "software",
      "user": {
        "id": 10,
        "username": "maria_garcia"
      },
      "assigned_to": {
        "id": 5,
        "username": "rafael_ulloa"
      },
      "created_at": "2024-01-22T14:00:00Z"
    },
    "message": "Ticket creado exitosamente"
  }
}
```

### PATCH /tickets/:id
Actualizar ticket (solo técnico asignado o admin).

**Request Body**:
```json
{
  "status": "resolved",
  "priority": 1,
  "assigned_to": 6
}
```

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "ticket": {
      "id": 123,
      "status": "resolved",
      "priority": 1,
      "assigned_to": {
        "id": 6,
        "username": "marlon_dotel"
      },
      "updated_at": "2024-01-22T14:30:00Z"
    },
    "message": "Ticket actualizado exitosamente"
  }
}
```

### DELETE /tickets/:id
Eliminar ticket (solo admin).

**Response Success (200)**:
```json
{
  "success": true,
  "message": "Ticket eliminado exitosamente"
}
```

## Comentarios

### POST /tickets/:id/comments
Agregar comentario a un ticket.

**Request Body**:
```json
{
  "content": "He actualizado el driver de la impresora...",
  "is_internal": false
}
```

**Response Success (201)**:
```json
{
  "success": true,
  "data": {
    "comment": {
      "id": 5,
      "ticket_id": 123,
      "user": {
        "id": 5,
        "username": "rafael_ulloa"
      },
      "content": "He actualizado el driver de la impresora...",
      "is_internal": false,
      "created_at": "2024-01-22T14:45:00Z"
    }
  }
}
```

## Usuarios

### GET /users/me
Obtener información del usuario autenticado.

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "user": {
      "id": 10,
      "username": "maria_garcia",
      "email": "m.garcia@example.com",
      "role": "user",
      "created_at": "2024-01-15T10:00:00Z",
      "stats": {
        "tickets_created": 15,
        "tickets_open": 3,
        "tickets_closed": 12
      }
    }
  }
}
```

### PATCH /users/me
Actualizar perfil del usuario.

**Request Body**:
```json
{
  "username": "nuevo_nombre",
  "email": "nuevo_email@example.com"
}
```

### PATCH /users/me/password
Cambiar contraseña.

**Request Body**:
```json
{
  "current_password": "password123",
  "new_password": "NewPassword456!",
  "new_password_confirm": "NewPassword456!"
}
```

## Estadísticas (Solo Técnicos y Admin)

### GET /stats/dashboard
Obtener estadísticas del dashboard.

**Response Success (200)**:
```json
{
  "success": true,
  "data": {
    "tickets": {
      "total": 450,
      "open": 85,
      "in_progress": 42,
      "resolved": 28,
      "closed": 295
    },
    "avg_resolution_time": {
      "critical": 3.2,
      "high": 18.5,
      "medium": 36.8,
      "low": 96.4
    },
    "sla_compliance": {
      "critical": 95.5,
      "high": 92.3,
      "medium": 88.7,
      "low": 94.1
    },
    "technician_performance": [
      {
        "user": {
          "id": 5,
          "username": "rafael_ulloa"
        },
        "tickets_resolved": 45,
        "avg_resolution_time": 24.5,
        "satisfaction_rating": 4.6
      }
    ]
  }
}
```

## Códigos de Estado HTTP

- `200 OK`: Solicitud exitosa
- `201 Created`: Recurso creado exitosamente
- `204 No Content`: Solicitud exitosa sin contenido de respuesta
- `400 Bad Request`: Datos de solicitud inválidos
- `401 Unauthorized`: No autenticado o token inválido
- `403 Forbidden`: No tiene permisos para esta acción
- `404 Not Found`: Recurso no encontrado
- `422 Unprocessable Entity`: Error de validación
- `500 Internal Server Error`: Error del servidor

## Códigos de Error

```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Descripción del error",
    "details": {
      "field": ["mensaje de validación"]
    }
  }
}
```

### Códigos Comunes

- `INVALID_CREDENTIALS`: Email o contraseña incorrectos
- `TOKEN_EXPIRED`: Token JWT expirado
- `TOKEN_INVALID`: Token JWT inválido
- `UNAUTHORIZED`: No autorizado
- `FORBIDDEN`: Acción prohibida
- `NOT_FOUND`: Recurso no encontrado
- `VALIDATION_ERROR`: Error de validación de datos
- `DUPLICATE_ENTRY`: El recurso ya existe
- `SERVER_ERROR`: Error interno del servidor

## Rate Limiting

La API tiene los siguientes límites:

- **Autenticados**: 100 requests por minuto
- **No autenticados**: 20 requests por minuto

Headers de respuesta:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1642867200
```

## Webhooks (Próximamente)

Sistema de webhooks para notificaciones en tiempo real:

- Ticket creado
- Ticket actualizado
- Ticket cerrado
- Comentario agregado

## Versioning

La API usa versionado en la URL: `/api/v1/`

Cuando se lance una nueva versión, la versión anterior será mantenida por al menos 6 meses.

## Contacto

Para soporte de la API:
- Email: api-support@guardian.com
- Documentación: https://docs.guardian.com
