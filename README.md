# CodeCanvas Studio

Un IDE web completo que combina edición de código, gestión de proyectos, control de versiones, documentación y funciones de colaboración.

## Características

- **Gestión de Proyectos**: Crear, editar y organizar proyectos con metadatos y etiquetas
- **Editor de Código Integrado**: Monaco Editor con resaltado de sintaxis para 50+ lenguajes
- **Control de Versiones**: Operaciones Git nativas con diff visual y resolución de conflictos
- **Documentación**: Editor Markdown con soporte para diagramas Mermaid
- **Colaboración**: Soporte multi-usuario con permisos granulares
- **UI Moderna**: Interfaz tipo VS Code con temas oscuro/claro

## Stack Tecnológico

### Backend
- Django 4.2 (Python)
- PostgreSQL
- GitPython para operaciones Git
- Django REST Framework
- Autenticación Django

### Frontend
- HTML5, CSS3, JavaScript ES6+
- Tailwind CSS para estilos
- Monaco Editor
- Mermaid.js para diagramas
- Fetch API para comunicación con backend

## Comenzando

### Prerrequisitos
- Python 3.9+
- PostgreSQL
- Git

### Instalación

1. Clonar el repositorio
2. Configurar backend:
   ```bash
   cd codecanvas_studio
   pip install -r requirements.txt
   ```

3. Configurar variables de entorno (ver `.env.example`)

4. Ejecutar migraciones:
   ```bash
   python manage.py migrate
   ```

5. Crear superusuario:
   ```bash
   python manage.py createsuperuser
   ```

6. Iniciar servidor de desarrollo:
   ```bash
   python manage.py runserver
   ```

## Estructura del Proyecto

```
CodeCanvas-Studio/
├── codecanvas_studio/     # Proyecto Django principal
├── apps/                  # Aplicaciones Django
│   ├── projects/          # Gestión de proyectos
│   ├── files/            # Gestión de archivos
│   ├── git_ops/          # Operaciones Git
│   ├── collaboration/    # Colaboración
│   └── documentation/    # Documentación
├── static/               # Archivos estáticos
├── templates/            # Plantillas HTML
└── media/               # Archivos de usuario
```

## Licencia

MIT License
