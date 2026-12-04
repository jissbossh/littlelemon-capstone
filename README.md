# Little Lemon Back-end Capstone Project

Este proyecto es una API RESTful construida con Django y Django REST Framework para el restaurante Little Lemon.

## Tecnologías utilizadas
- Django
- Django REST Framework
- MySQL
- Djoser (Autenticación)
- Insomnia (Pruebas de API)

## Rutas de la API para probar

### Autenticación y Registro (Djoser)
- `POST /api/auth/users/` -> Registrar un nuevo usuario.
- `POST /api/auth/token/login/` -> Obtener token de autenticación.
- `GET /api/auth/users/me/` -> Obtener datos del usuario autenticado.

### Menú
- `GET /api/menu/` -> Ver todos los elementos del menú (Acceso público).
- `POST /api/menu/` -> Crear un elemento del menú (Requiere token).
- `GET /api/menu/{id}/` -> Ver un elemento específico.

### Reservas
- `GET /api/bookings/` -> Ver todas las reservas (Requiere token).
- `POST /api/bookings/` -> Crear una nueva reserva (Requiere token).
- `GET /api/bookings/{id}/` -> Ver una reserva específica.

## Instrucciones de Instalación
1. Clonar el repositorio: `git clone <URL>`
2. Crear y activar el entorno virtual: `python -m venv venv` y `source venv/bin/activate` (o `venv\Scripts\activate` en Windows).
3. Instalar dependencias: `pip install -r requirements.txt`
4. Configurar la base de datos MySQL en `littlelemon/settings.py`.
5. Ejecutar migraciones: `python manage.py makemigrations` y `python manage.py migrate`
6. Ejecutar el servidor: `python manage.py runserver`