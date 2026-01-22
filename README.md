# Sistema de Soporte Técnico - Soporte Sistema Guardian

## 📋 Descripción

Sistema de gestión de tickets de soporte técnico diseñado para optimizar la atención y resolución de problemas técnicos en entornos empresariales y educativos. Permite el seguimiento completo del ciclo de vida de cada solicitud de soporte.

## 👥 Equipo de Desarrollo

- **Líder**: Rafael Ulloa - [@rulloa05]
- **Desarrollador**: Carla Sbarra - [@usuario-github-carla]
- **Desarrollador**: Marlon Dotel - [@Marlonfofi10]

## 🎯 Problema que Resuelve

### Contexto
Las organizaciones enfrentan dificultades para gestionar múltiples solicitudes de soporte técnico de manera eficiente. Los problemas comunes incluyen:

- Pérdida de tickets en correos electrónicos
- Falta de seguimiento del estado de las solicitudes
- Duplicación de esfuerzos en problemas similares
- Ausencia de priorización clara
- Dificultad para medir tiempos de respuesta

### Solución
Guardian proporciona una plataforma centralizada que:

- Organiza todas las solicitudes en un sistema unificado
- Permite priorización automática basada en criterios definidos
- Facilita la asignación inteligente de tickets a técnicos especializados
- Genera reportes y métricas de desempeño
- Mantiene un historial completo de todas las interacciones

## ✨ Características Principales

### Para Usuarios
- ✅ Creación rápida de tickets con formularios intuitivos
- ✅ Seguimiento en tiempo real del estado de solicitudes
- ✅ Notificaciones automáticas por email
- ✅ Historial completo de tickets anteriores
- ✅ Sistema de valoración de servicio

### Para Técnicos
- ✅ Panel de tickets asignados con priorización
- ✅ Sistema de comentarios y actualizaciones
- ✅ Base de conocimientos integrada
- ✅ Herramientas de colaboración entre técnicos
- ✅ Temporizador de tiempo dedicado

### Para Administradores
- ✅ Dashboard con estadísticas en tiempo real
- ✅ Asignación automática y manual de tickets
- ✅ Gestión de usuarios y permisos
- ✅ Reportes personalizables
- ✅ Configuración de SLAs (Service Level Agreements)

## 🛠️ Tecnologías

### Backend
- Python 3.11+
- Flask / Django (Framework web)
- PostgreSQL (Base de datos)
- SQLAlchemy (ORM)

### Frontend
- HTML5, CSS3, JavaScript
- Bootstrap 5 (UI Framework)
- Chart.js (Gráficos y estadísticas)

### Herramientas
- Git / GitHub (Control de versiones)
- Docker (Containerización)
- SMTP (Envío de notificaciones)

## 📂 Estructura del Proyecto

```
soporte-sistema-Guardian/
├── src/
│   ├── models/          # Modelos de base de datos
│   ├── controllers/     # Lógica de negocio
│   ├── views/           # Templates y vistas
│   ├── routes/          # Definición de rutas
│   ├── utils/           # Utilidades y helpers
│   └── static/          # Archivos estáticos (CSS, JS, imágenes)
├── docs/
│   ├── casos_de_uso/    # Documentación de casos de uso
│   ├── diagramas/       # Diagramas UML y arquitectura
│   ├── manual_usuario/  # Guía para usuarios finales
│   └── manual_tecnico/  # Documentación técnica
├── tests/
│   ├── unit/            # Pruebas unitarias
│   ├── integration/     # Pruebas de integración
│   └── fixtures/        # Datos de prueba
├── config/
│   ├── development.py   # Configuración de desarrollo
│   ├── production.py    # Configuración de producción
│   └── testing.py       # Configuración de pruebas
├── migrations/          # Migraciones de base de datos
├── scripts/             # Scripts de utilidad
├── .gitignore
├── requirements.txt     # Dependencias de Python
├── docker-compose.yml   # Configuración de Docker
├── LICENSE
└── README.md
```

## 🚀 Instalación

### Prerrequisitos
- Python 3.11 o superior
- PostgreSQL 14 o superior
- Git

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone https://github.com/[usuario]/soporte-sistema-Guardian.git
cd soporte-sistema-Guardian
```

2. **Crear entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar base de datos**
```bash
# Crear base de datos en PostgreSQL
createdb guardian_db

# Ejecutar migraciones
python manage.py migrate
```

5. **Configurar variables de entorno**
```bash
cp .env.example .env
# Editar .env con tus configuraciones
```

6. **Ejecutar el servidor**
```bash
python manage.py runserver
```

La aplicación estará disponible en `http://localhost:5000`

## 📖 Uso

### Crear un Ticket
1. Acceder al sistema con credenciales
2. Hacer clic en "Nuevo Ticket"
3. Completar formulario con descripción del problema
4. Seleccionar categoría y prioridad
5. Enviar ticket

### Seguimiento de Tickets
1. Acceder al panel "Mis Tickets"
2. Ver estado actual de cada solicitud
3. Recibir notificaciones automáticas de actualizaciones

## 🧪 Pruebas

```bash
# Ejecutar todas las pruebas
pytest

# Ejecutar con cobertura
pytest --cov=src tests/

# Ejecutar pruebas específicas
pytest tests/unit/test_tickets.py
```

## 🤝 Contribución

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📋 Roadmap

- [x] Diseño de la arquitectura
- [x] Configuración inicial del proyecto
- [ ] Implementación de autenticación
- [ ] Sistema de tickets básico
- [ ] Panel de administración
- [ ] Sistema de notificaciones
- [ ] Reportes y estadísticas
- [ ] API REST
- [ ] Aplicación móvil

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 📧 Contacto

- Marlon Dotel - m.dotel7@unapec.edu.do
- Rafael Ulloa - r.ulloa8@unapec.edu.do
- Carla Sbarra - c.sbarra@unapec.edu.do

**Enlace del Proyecto**: https://github.com/[usuario]/soporte-sistema-Guardian

---

⭐ Si este proyecto te resulta útil, considera darle una estrella en GitHub!
