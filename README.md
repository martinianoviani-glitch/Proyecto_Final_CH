# Mi Blog — Proyecto Final (Django)

Aplicación web tipo blog desarrollada con Django. Permite a los usuarios registrarse, iniciar sesión,
gestionar su perfil, y crear/editar/publicar entradas de blog con imágenes y categorías. Incluye panel
de administración completo y formularios con validaciones propias.

## Funcionalidades

- **Panel de administración (Django Admin):** gestión de usuarios, perfiles, categorías y posts.
- **Registro y perfiles de usuario:** alta de cuenta, login, logout y edición de perfil (bio, ubicación, avatar).
- **Páginas funcionales:** listado de posts con paginación y filtro por categoría, detalle de cada post,
  página estática "Acerca de".
- **Formularios con validación:**
  - Registro: valida que el email no esté repetido.
  - Posts: título mínimo de 5 caracteres, contenido mínimo de 20 caracteres.

## Estructura del proyecto

```
blogproject/
├── blog/            # App principal: posts, categorías, vistas, formularios
├── accounts/         # App de usuarios: registro, login, perfil
├── blogproject/      # Configuración del proyecto (settings, urls)
├── templates/        # Template base compartido
├── static/           # CSS
├── requirements.txt
├── Procfile          # Para despliegue en Render/Railway/Heroku
└── manage.py
```

## Requisitos previos

- Python 3.11+
- pip
- (Opcional) entorno virtual

## Instalación y ejecución local

```bash
# 1. Clonar el repositorio
git clone <URL_DEL_REPOSITORIO>
cd blogproject

# 2. Crear y activar entorno virtual
python3 -m venv venv
source venv/bin/activate   # En Windows: venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Aplicar migraciones
python manage.py migrate

# 5. Crear superusuario (para acceder al admin)
python manage.py createsuperuser

# 6. Recolectar archivos estáticos
python manage.py collectstatic

# 7. Levantar el servidor de desarrollo
python manage.py runserver
```

La aplicación quedará disponible en `http://127.0.0.1:8000/` y el panel de administración en
`http://127.0.0.1:8000/admin/`.

## Variables de entorno (para despliegue)

| Variable        | Descripción                                  | Ejemplo                     |
|-----------------|-----------------------------------------------|------------------------------|
| `SECRET_KEY`    | Clave secreta de Django                       | (generar una nueva)          |
| `DEBUG`         | Modo debug                                    | `False` en producción        |
| `ALLOWED_HOSTS` | Hosts permitidos, separados por coma          | `mi-blog.onrender.com`       |

## Despliegue

El proyecto está preparado para desplegarse en servicios como **Render**, **Railway** o **PythonAnywhere**:

- `requirements.txt` con todas las dependencias.
- `Procfile` con el comando de arranque (`gunicorn`).
- `whitenoise` configurado para servir archivos estáticos en producción.
- `collectstatic` listo para ejecutarse en el build.

### URL pública

> Completar con la URL una vez desplegado (Render / Railway / PythonAnywhere), o indicar que se
> utilizó una simulación con Ngrok para la demo.

## Autor

Proyecto final del curso de Python/Django.
