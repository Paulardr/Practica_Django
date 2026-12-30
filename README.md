# API REST - Gestión de preferencias musicales con Django

## Descripción del proyecto

API REST desarrollada utilizando Python, Django y Django REST Framework para la gestión de usuarios y sus preferencias musicales, integrando Spotify Web API como servicio externo.

Este proyecto se basa en realizar una adaptación de la API REST desarrollada anteriormente con Flask, incorporando el ORM de Django para la gestión de la base de datos y una arquitectura modular basada en aplicaciones.

## Funcionalidades

- Gestión de usuarios (CRUD).
- Consulta de canciones y artistas mediante Spotify Web API.
- Gestión de preferencias musicales (like/dislike).
- Gestión de artistas favoritos.
- Creación, consulta, modificación y eliminación de playlists.
- Gestión de canciones asociadas a playlists.
- Consulta de estadísticas musicales de los usuarios.

## Tecnologías utilizadas

- Python.
- Django.
- Django REST Framework.
- Django ORM.
- MySQL.
- MySQL Workbench.
- Spotify Web API.
- Postman.
- Visual Studio Code.
- Git y GitHub.

## Arquitectura del proyecto

El proyecto se organiza en diferentes aplicaciones de Django, separando las funcionalidades de la API REST:

| Aplicación | Funcionalidad |
|---|---|
| `api_server` | Configuración general del proyecto y registro de rutas. |
| `api_view_users` | Gestión de usuarios. |
| `api_view_spotify` | Integración con Spotify Web API. |
| `api_view_preferences` | Gestión de preferencias de canciones. |
| `api_view_favorite_artists` | Gestión de artistas favoritos. |
| `api_view_playlists` | Gestión de playlists y sus canciones. |
| `api_view_statistics` | Consulta de estadísticas musicales. |

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/Paulardr/Practica_Django.git
cd Practica_Django
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv .venv
```

Activación del entorno virtual en Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar la base de datos

Para el funcionamiento del proyecto es necesario disponer de MySQL Server 8.4 o superior.

Crear la base de datos mediante la siguiente sentencia SQL:

```sql
CREATE DATABASE preferenciasmusicales_django
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

### 5. Configurar las variables de entorno

Crear un fichero `.env` en el directorio raíz del proyecto, utilizando como referencia el fichero `.env.template` incluido en el repositorio.

```dotenv
DB_NAME=preferenciasmusicales_django
DB_USER=
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=3306
SPOTIFY_CLIENT_ID=
SPOTIFY_CLIENT_SECRET=
```

Completar las variables con las credenciales correspondientes de MySQL y Spotify Developer.

Las credenciales de Spotify se obtienen mediante el registro de una aplicación en Spotify Developer Dashboard, utilizando el mecanismo de autenticación Client Credentials.

El fichero `.env` se encuentra excluido del control de versiones mediante `.gitignore` para evitar la exposición de credenciales.

### 6. Aplicar las migraciones

Ejecutar el siguiente comando para generar las tablas de la base de datos a partir de las migraciones del proyecto:

```bash
python manage.py migrate
```

### 7. Ejecutar el proyecto

Comprobar la configuración:

```bash
python manage.py check
```

Iniciar el servidor de desarrollo:

```bash
python manage.py runserver
```

La API REST estará disponible en:

```text
http://127.0.0.1:8000/
```

## Endpoints disponibles

### Usuarios

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api-users-view/usuarios` | Consultar todos los usuarios. |
| POST | `/api-users-view/usuarios` | Registrar un usuario. |
| GET | `/api-users-view/usuarios/{id_usuario}` | Consultar un usuario. |
| PUT | `/api-users-view/usuarios/{id_usuario}` | Modificar un usuario. |
| DELETE | `/api-users-view/usuarios/{id_usuario}` | Eliminar un usuario. |

### Spotify Web API

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api-spotify-view/canciones/{id_cancion}` | Consultar una canción. |
| GET | `/api-spotify-view/artistas/{id_artista}` | Consultar un artista. |

### Preferencias musicales

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api-preferences-view/usuarios/{id_usuario}/preferencias` | Consultar preferencias. |
| POST | `/api-preferences-view/usuarios/{id_usuario}/preferencias` | Registrar una preferencia. |
| PUT | `/api-preferences-view/usuarios/{id_usuario}/preferencias/{id_cancion_spotify}` | Modificar una preferencia. |
| DELETE | `/api-preferences-view/usuarios/{id_usuario}/preferencias/{id_cancion_spotify}` | Eliminar una preferencia. |

### Artistas favoritos

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api-favorite-artists-view/usuarios/{id_usuario}/artistas-favoritos` | Consultar artistas favoritos. |
| POST | `/api-favorite-artists-view/usuarios/{id_usuario}/artistas-favoritos` | Registrar un artista favorito. |
| DELETE | `/api-favorite-artists-view/usuarios/{id_usuario}/artistas-favoritos/{id_artista_spotify}` | Eliminar un artista favorito. |

### Playlists y canciones

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api-playlists-view/usuarios/{id_usuario}/playlists` | Consultar todas las playlists. |
| POST | `/api-playlists-view/usuarios/{id_usuario}/playlists` | Crear una playlist. |
| GET | `/api-playlists-view/usuarios/{id_usuario}/playlists/{id_playlist}` | Consultar una playlist. |
| PUT | `/api-playlists-view/usuarios/{id_usuario}/playlists/{id_playlist}` | Modificar una playlist. |
| DELETE | `/api-playlists-view/usuarios/{id_usuario}/playlists/{id_playlist}` | Eliminar una playlist. |
| GET | `/api-playlists-view/usuarios/{id_usuario}/playlists/{id_playlist}/canciones` | Consultar las canciones de una playlist. |
| POST | `/api-playlists-view/usuarios/{id_usuario}/playlists/{id_playlist}/canciones` | Añadir una canción a una playlist. |
| DELETE | `/api-playlists-view/usuarios/{id_usuario}/playlists/{id_playlist}/canciones/{id_cancion_spotify}` | Eliminar una canción de una playlist. |

### Estadísticas musicales

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api-statistics-view/usuarios/{id_usuario}/estadisticas` | Consultar las estadísticas musicales de un usuario. |

## Pruebas

Para la comprobación del funcionamiento de la API REST se utiliza Postman, realizando peticiones HTTP a los diferentes endpoints y verificando los datos devueltos, los códigos de respuesta y la gestión de errores.

Las peticiones que requieren un cuerpo deben utilizar el formato JSON y la cabecera `Content-Type: application/json`.

## Pruebas automatizadas

El proyecto incluye 26 pruebas automatizadas implementadas mediante `APITestCase` de Django REST Framework en las siguientes aplicaciones:

| Aplicación | Número de pruebas |
|---|---:|
| Usuarios | 7 |
| Preferencias musicales | 6 |
| Artistas favoritos | 4 |
| Playlists | 9 |
| **Total** | **26** |

Las pruebas permiten verificar las principales operaciones de la API, las validaciones, las restricciones de duplicidad y la eliminación en cascada de registros.

Para las pruebas que requieren la consulta de información a Spotify, se ha utilizado `unittest.mock` para simular las respuestas de la API externa.

Para ejecutar todas las pruebas, utilizar el siguiente comando desde el directorio raíz del proyecto, con el entorno virtual activado y el servidor MySQL en funcionamiento:

```bash
python manage.py test --verbosity 2
```

Django crea una base de datos temporal para la ejecución de las pruebas, evitando modificar los datos originales de la aplicación. Esta base de datos se elimina automáticamente al finalizar el proceso.

No es necesario iniciar el servidor de Django para ejecutar las pruebas.

## Autora

Paula Rey.
