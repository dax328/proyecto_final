🎓 Plataforma de Cursos Online ECCI

Este es el proyecto de la Plataforma de Cursos para Ingeniería de Sistemas. Está construido utilizando Python (Django) en el backend, Bootstrap para el diseño frontend, y está completamente "dockerizado" para garantizar que funcione idénticamente en las computadoras de todos los miembros del equipo.

👥 Equipo de Desarrollo

David - Felipe - Brayan

🛠️ Requisitos Previos

Antes de ejecutar este proyecto, asegúrate de tener instalado lo siguiente en tu computadora:

WSL (Windows Subsystem for Linux) con una distribución como Ubuntu instalada.

Docker Desktop (Asegúrate de que la integración con WSL2 esté activada en los ajustes de Docker).

Git instalado en tu terminal de WSL.

🚀 Guía de Instalación y Ejecución

Sigue estos pasos en orden para levantar la página web en tu computadora por primera vez. Todos los comandos deben ejecutarse dentro de la terminal de WSL (Ubuntu).

1. Clonar el repositorio

Abre tu terminal y descarga el proyecto:

git clone <AQUI_PONES_EL_LINK_DE_TU_REPOSITORIO>
cd plataforma_cursos_final


2. Arreglar permisos (Importante en WSL)

Para evitar errores al momento de que Docker cree archivos o al intentar guardar cambios en VS Code, reclama la propiedad de la carpeta:

sudo chown -R $USER:$USER .


3. Construir y Levantar el Servidor

Deja que Docker descargue las dependencias (Django, Python, etc.) y levante el servidor en segundo plano:

sudo docker compose up --build -d


(Nota: La primera vez puede tardar unos minutos mientras descarga las imágenes).

4. Preparar la Base de Datos

Aplica las migraciones para que Django cree las tablas en la base de datos:

sudo docker compose exec web python manage.py migrate


5. Crear una cuenta de Administrador

Crea tu propio usuario "Superuser" para tener control total de la plataforma y acceder al Panel Admin:

sudo docker compose exec web python manage.py createsuperuser


(Te pedirá un nombre de usuario, correo y contraseña. Nota: la contraseña no se ve mientras la escribes, es normal).

6. Poblar la Base de Datos (Opcional pero recomendado)

Si quieres tener cursos ficticios y un usuario profesor de prueba para no ver la página vacía, ejecuta el script de datos:

sudo docker compose exec web python poblar_datos.py


Usuario profesor de prueba: profesor_ecci

Contraseña: ecci2026

🌐 Acceder a la Plataforma

Una vez completados los pasos anteriores, abre tu navegador web favorito y entra a:
👉 http://localhost:8000

🚑 Solución de Problemas (Troubleshooting)

Si en algún momento el navegador te muestra un error como ERR_EMPTY_RESPONSE o la terminal arroja una advertencia sobre "orphan containers" (contenedores huérfanos), limpia el entorno ejecutando:

# 1. Apaga los contenedores actuales
sudo docker compose down --remove-orphans

# 2. Vuelve a levantarlos
sudo docker compose up -d


📝 Comandos Útiles para el Desarrollo

Ver los logs (errores) en tiempo real: sudo docker compose logs -f web

Detener el servidor: sudo docker compose stop

Reiniciar el servidor (útil si cambiaste un archivo urls.py): sudo docker compose restart web

Crear nuevas migraciones (si modificas models.py): sudo docker compose exec web python manage.py makemigrations