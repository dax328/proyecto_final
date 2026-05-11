from django.db import models
from django.contrib.auth.models import User

class Curso(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título del Curso")
    descripcion = models.TextField(verbose_name="Descripción")
    profesor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cursos_dictados')
    imagen_portada = models.ImageField(upload_to='cursos_portadas/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo

class Leccion(models.Model):
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='lecciones')
    titulo = models.CharField(max_length=200)
    contenido = models.TextField(help_text="Texto explicativo o contenido de la lección")
    enlace_video = models.URLField(blank=True, null=True, help_text="Enlace a YouTube o Vimeo")
    archivo_pdf = models.FileField(upload_to='lecciones_material/', blank=True, null=True)
    orden = models.PositiveIntegerField(default=0, help_text="Orden de la lección en el curso")

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return f"{self.curso.titulo} - {self.titulo}"

class Inscripcion(models.Model):
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE, related_name='inscripciones')
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, related_name='estudiantes_inscritos')
    fecha_inscripcion = models.DateTimeField(auto_now_add=True)
    completado = models.BooleanField(default=False)

    class Meta:
        unique_together = ('estudiante', 'curso') # Evita que un estudiante se inscriba dos veces

    def __str__(self):
        return f"{self.estudiante.username} -> {self.curso.titulo}"