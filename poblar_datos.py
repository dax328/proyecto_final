import os
import django

# Configurar el entorno de Django para que el script pueda interactuar con los modelos
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from cursos.models import Curso, Leccion

def poblar_base_datos():
    print("Iniciando la creación de datos ficticios...")

    # 1. Crear un usuario Profesor (si no existe)
    profesor, created = User.objects.get_or_create(
        username='profesor_ecci',
        defaults={
            'email': 'profesor@ecci.edu.co',
            'is_staff': True, # Esto es clave para que pueda acceder al panel de profesor
            'is_active': True
        }
    )
    if created:
        profesor.set_password('ecci2026') # Contraseña genérica
        profesor.save()
        print(f"Profesor creado: {profesor.username} (Contraseña: ecci2026)")
    else:
        print(f"Profesor {profesor.username} ya existe.")

    # 2. Datos de los cursos ficticios de Ingeniería de Sistemas
    datos_cursos = [
        {
            "titulo": "Introducción a Python y Django",
            "descripcion": "Aprende los fundamentos de Python y cómo construir aplicaciones web escalables utilizando el framework Django. Ideal para el desarrollo backend moderno.",
        },
        {
            "titulo": "Arquitectura de Bases de Datos Relacionales",
            "descripcion": "Comprende el diseño, normalización y optimización de bases de datos usando PostgreSQL y MySQL. Fundamental para cualquier Ingeniero de Sistemas.",
        },
        {
            "titulo": "Desarrollo Frontend con React y Tailwind",
            "descripcion": "Domina la creación de interfaces de usuario interactivas y responsivas. Conecta el frontend con APIs y mejora la experiencia de usuario (UX/UI).",
        },
        {
            "titulo": "Fundamentos de Redes y Seguridad Informática",
            "descripcion": "Conoce los protocolos de comunicación, modelos OSI/TCP-IP y las mejores prácticas para asegurar la información en entornos corporativos.",
        }
    ]

    # 3. Crear los cursos y sus lecciones
    for datos in datos_cursos:
        curso, curso_creado = Curso.objects.get_or_create(
            titulo=datos["titulo"],
            defaults={
                'descripcion': datos["descripcion"],
                'profesor': profesor,
                'activo': True
            }
        )
        
        if curso_creado:
            print(f"  -> Curso creado: {curso.titulo}")
            
            # Crear 3 lecciones ficticias para cada curso nuevo
            for i in range(1, 4):
                Leccion.objects.create(
                    curso=curso,
                    titulo=f"Módulo {i}: Conceptos Básicos y Práctica",
                    contenido=f"Este es el contenido detallado de la lección {i} del curso {curso.titulo}. Aquí el profesor explicará la teoría y propondrá ejercicios prácticos.",
                    orden=i
                )
            print(f"     + 3 lecciones añadidas al curso.")

    print("¡Base de datos poblada exitosamente!")

if __name__ == '__main__':
    poblar_base_datos()