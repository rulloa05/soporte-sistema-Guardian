# Guía de Contribución

¡Gracias por tu interés en contribuir al Sistema Guardian! Este documento proporciona directrices para contribuir al proyecto.

## Tabla de Contenidos

- [Código de Conducta](#código-de-conducta)
- [Cómo Contribuir](#cómo-contribuir)
- [Reportar Bugs](#reportar-bugs)
- [Sugerir Mejoras](#sugerir-mejoras)
- [Pull Requests](#pull-requests)
- [Estándares de Código](#estándares-de-código)
- [Proceso de Revisión](#proceso-de-revisión)

## Código de Conducta

Este proyecto se adhiere a un código de conducta. Al participar, se espera que mantengas este código. Por favor reporta comportamiento inaceptable a los mantenedores del proyecto.

### Nuestros Valores

- **Respeto**: Trata a todos con respeto y profesionalismo
- **Colaboración**: Trabaja en equipo y comparte conocimiento
- **Calidad**: Mantén altos estándares en el código
- **Transparencia**: Comunica abiertamente sobre decisiones y cambios

## Cómo Contribuir

### Configuración del Entorno

1. Haz fork del repositorio
2. Clona tu fork localmente:
```bash
git clone https://github.com/tu-usuario/soporte-sistema-Guardian.git
cd soporte-sistema-Guardian
```

3. Agrega el repositorio original como remote:
```bash
git remote add upstream https://github.com/[usuario-original]/soporte-sistema-Guardian.git
```

4. Crea un entorno virtual e instala dependencias:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Dependencias de desarrollo
```

5. Crea una rama para tu trabajo:
```bash
git checkout -b feature/nombre-descriptivo
```

## Reportar Bugs

Antes de reportar un bug, verifica que no haya sido reportado ya en los [Issues](../../issues).

### Cómo Reportar un Bug

Usa la plantilla de issue de bug y proporciona:

1. **Título descriptivo**: Resume el problema en una línea
2. **Descripción detallada**: Explica qué esperabas y qué ocurrió
3. **Pasos para reproducir**:
   - Paso 1
   - Paso 2
   - Paso 3
4. **Comportamiento esperado**: Qué debería ocurrir
5. **Comportamiento actual**: Qué ocurre realmente
6. **Capturas de pantalla**: Si es relevante
7. **Entorno**:
   - OS: [ej. Windows 10]
   - Navegador: [ej. Chrome 120]
   - Versión del sistema: [ej. 1.2.0]
8. **Información adicional**: Logs, mensajes de error, etc.

## Sugerir Mejoras

Las sugerencias de mejoras son bienvenidas. Usa la plantilla de issue de feature request y proporciona:

1. **Problema a resolver**: ¿Qué problema resuelve esta mejora?
2. **Solución propuesta**: Describe tu idea de implementación
3. **Alternativas consideradas**: Otras soluciones que consideraste
4. **Impacto**: Beneficios esperados
5. **Recursos necesarios**: Tiempo, habilidades, etc.

## Pull Requests

### Antes de Crear un PR

1. Asegúrate de que tu código pasa todas las pruebas
2. Actualiza la documentación si es necesario
3. Sigue los estándares de código del proyecto
4. Mantén los commits limpios y organizados

### Proceso de Pull Request

1. **Actualiza tu rama con los últimos cambios**:
```bash
git fetch upstream
git rebase upstream/main
```

2. **Ejecuta las pruebas**:
```bash
pytest
pytest --cov=src tests/  # Con cobertura
```

3. **Ejecuta el linter**:
```bash
flake8 src/
black src/ --check
isort src/ --check-only
```

4. **Crea el Pull Request**:
   - Usa un título descriptivo
   - Referencia el issue relacionado (si existe)
   - Describe los cambios realizados
   - Incluye capturas de pantalla si hay cambios visuales
   - Marca si es work in progress con [WIP]

### Plantilla de Pull Request

```markdown
## Descripción
[Describe los cambios realizados]

## Tipo de Cambio
- [ ] Bug fix (cambio que corrige un issue)
- [ ] Nueva feature (cambio que agrega funcionalidad)
- [ ] Breaking change (cambio que afecta funcionalidad existente)
- [ ] Documentación

## ¿Cómo se ha probado?
[Describe las pruebas realizadas]

## Checklist
- [ ] Mi código sigue el estilo del proyecto
- [ ] He realizado una auto-revisión de mi código
- [ ] He comentado el código en áreas difíciles de entender
- [ ] He actualizado la documentación
- [ ] Mis cambios no generan nuevas advertencias
- [ ] He agregado pruebas que demuestran que mi fix funciona
- [ ] Las pruebas unitarias nuevas y existentes pasan localmente
- [ ] He actualizado el CHANGELOG.md

## Issue Relacionado
Fixes #[número del issue]

## Capturas de Pantalla (si aplica)
[Agrega capturas aquí]
```

## Estándares de Código

### Python

#### Estilo
- Seguir [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Usar [Black](https://github.com/psf/black) para formateo automático
- Usar [isort](https://pycqa.github.io/isort/) para ordenar imports
- Máximo 100 caracteres por línea

#### Convenciones de Nombres
- **Clases**: `PascalCase` (ej: `TicketManager`)
- **Funciones/Variables**: `snake_case` (ej: `create_ticket`)
- **Constantes**: `UPPER_SNAKE_CASE` (ej: `MAX_FILE_SIZE`)
- **Privados**: Prefijo `_` (ej: `_internal_method`)

#### Docstrings
Usar formato Google:

```python
def create_ticket(title: str, description: str, priority: int) -> Ticket:
    """Crea un nuevo ticket de soporte.
    
    Args:
        title: Título descriptivo del ticket
        description: Descripción detallada del problema
        priority: Nivel de prioridad (1-4)
        
    Returns:
        Instancia del ticket creado
        
    Raises:
        ValueError: Si los parámetros son inválidos
        DatabaseError: Si hay problemas al guardar
    """
    pass
```

#### Type Hints
Usar type hints en todas las funciones:

```python
from typing import List, Optional, Dict

def get_tickets(user_id: int, status: Optional[str] = None) -> List[Dict]:
    pass
```

### Git

#### Commits
Seguir [Conventional Commits](https://www.conventionalcommits.org/):

```
tipo(alcance): descripción breve

[cuerpo opcional]

[footer opcional]
```

**Tipos permitidos**:
- `feat`: Nueva funcionalidad
- `fix`: Corrección de bug
- `docs`: Cambios en documentación
- `style`: Cambios de formato (sin afectar lógica)
- `refactor`: Refactorización de código
- `test`: Agregar o modificar tests
- `chore`: Tareas de mantenimiento

**Ejemplos**:
```
feat(tickets): agregar filtro por categoría
fix(auth): corregir validación de tokens expirados
docs(readme): actualizar instrucciones de instalación
```

#### Ramas
- `main`: Código de producción estable
- `develop`: Rama de desarrollo principal
- `feature/nombre`: Nuevas funcionalidades
- `fix/nombre`: Corrección de bugs
- `hotfix/nombre`: Correcciones urgentes en producción
- `docs/nombre`: Actualizaciones de documentación

### Testing

#### Cobertura
- Mantener cobertura mínima del 80%
- Toda nueva funcionalidad debe incluir tests
- Tests deben ser independientes y reproducibles

#### Estructura de Tests
```python
import pytest
from src.models.ticket import Ticket

class TestTicket:
    """Tests para el modelo Ticket."""
    
    def test_create_ticket_success(self):
        """Debe crear un ticket con datos válidos."""
        ticket = Ticket(title="Test", description="Test desc")
        assert ticket.title == "Test"
        
    def test_create_ticket_invalid_title(self):
        """Debe fallar con título inválido."""
        with pytest.raises(ValueError):
            Ticket(title="", description="Test desc")
```

#### Fixtures
Usar fixtures de pytest para datos de prueba:

```python
@pytest.fixture
def sample_ticket():
    """Fixture que proporciona un ticket de ejemplo."""
    return Ticket(
        title="Problema de red",
        description="No puedo conectarme",
        priority=2
    )

def test_update_status(sample_ticket):
    sample_ticket.status = "in_progress"
    assert sample_ticket.status == "in_progress"
```

## Proceso de Revisión

### Para Revisores

Al revisar un PR, verifica:

1. **Funcionalidad**: ¿El código hace lo que debe hacer?
2. **Calidad**: ¿Es mantenible, legible y eficiente?
3. **Tests**: ¿Hay tests adecuados?
4. **Documentación**: ¿Está actualizada?
5. **Estilo**: ¿Sigue los estándares del proyecto?

### Tipos de Comentarios

- **Crítico** 🔴: Debe solucionarse antes de merge
- **Importante** 🟡: Debería solucionarse, se puede discutir
- **Sugerencia** 🟢: Opcional, mejora recomendada
- **Pregunta** ❓: Necesita aclaración

### Tiempo de Respuesta

- **PRs pequeños** (<100 líneas): 24 horas
- **PRs medianos** (100-500 líneas): 48 horas
- **PRs grandes** (>500 líneas): 1 semana

## Recursos Adicionales

- [Documentación del Proyecto](./docs/)
- [Guía de Arquitectura](./docs/arquitectura.md)
- [FAQ](./docs/faq.md)
- [Roadmap](./ROADMAP.md)

## Contacto

Si tienes preguntas:
- Abre un issue con la etiqueta `question`
- Contacta al equipo por email
- Únete a nuestro canal de discusión

## Agradecimientos

¡Gracias por contribuir al Sistema Guardian! Tu ayuda es invaluable para hacer de este proyecto un mejor software para todos.

---

**Nota**: Esta guía está en constante evolución. Si tienes sugerencias para mejorarla, ¡no dudes en proponer cambios!
