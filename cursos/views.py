from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Curso, Leccion, Inscripcion
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth import login
from .forms import RegistroUsuarioForm
# =====================================================================
# 1. MÓDULO PÚBLICO
# =====================================================================
class RegistroView(CreateView):
    """
    Vista Pública: Permite a un nuevo usuario registrarse como Estudiante o Profesor.
    """
    template_name = 'cursos/registro.html'
    form_class = RegistroUsuarioForm
    success_url = reverse_lazy('catalogo')

    def form_valid(self, form):
        # Guardamos el usuario
        user = form.save()
        # Lo logueamos automáticamente después de registrarse
        login(self.request, user)
        return redirect(self.success_url)
    
class CatalogoCursosView(ListView):
    """
    Vista Pública: Muestra el catálogo de cursos disponibles a cualquier usuario.
    No requiere autenticación.
    """
    model = Curso
    template_name = 'cursos/publico_catalogo.html'
    context_object_name = 'cursos'
    
    def get_queryset(self):
        # Solo mostrar cursos que estén activos
        return Curso.objects.filter(activo=True).order_by('-fecha_creacion')

class CursoDetalleView(DetailView):
    """
    Vista Pública: Muestra el detalle de un curso específico.
    """
    model = Curso
    template_name = 'cursos/publico_detalle_curso.html'
    context_object_name = 'curso'


# =====================================================================
# 2. MÓDULOS PRIVADOS
# =====================================================================

# --- MÓDULO PRIVADO 1: PANEL DE ESTUDIANTE ---

class PanelEstudianteView(LoginRequiredMixin, ListView):
    """
    Vista Privada: Muestra los cursos a los que el estudiante está inscrito.
    Requiere que el usuario esté logueado (LoginRequiredMixin).
    """
    model = Inscripcion
    template_name = 'cursos/privado_estudiante_panel.html'
    context_object_name = 'mis_inscripciones'

    def get_queryset(self):
        # Filtra las inscripciones solo para el usuario logueado actualmente
        return Inscripcion.objects.filter(estudiante=self.request.user)

# --- MÓDULO PRIVADO 2: PANEL DE PROFESOR ---

class EsProfesorMixin(UserPassesTestMixin):
    """
    Mixin personalizado para verificar si el usuario tiene rol de profesor.
    Para este caso, validamos si es parte del "staff" de Django.
    """
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_staff

class PanelProfesorView(LoginRequiredMixin, EsProfesorMixin, ListView):
    """
    Vista Privada: Muestra los cursos creados por el profesor logueado.
    Requiere login Y pasar la prueba de rol de Profesor.
    """
    model = Curso
    template_name = 'cursos/privado_profesor_panel.html'
    context_object_name = 'mis_cursos_creados'

    def get_queryset(self):
        # Retorna solo los cursos donde el profesor es el usuario actual
        return Curso.objects.filter(profesor=self.request.user)

class CrearCursoView(LoginRequiredMixin, EsProfesorMixin, CreateView):
    """
    Vista Privada: Permite a un profesor crear un nuevo curso.
    """
    model = Curso
    template_name = 'cursos/privado_profesor_crear_curso.html'
    fields = ['titulo', 'descripcion', 'imagen_portada', 'activo']
    success_url = reverse_lazy('panel_profesor')

    def form_valid(self, form):
        # Asigna automáticamente el profesor actual al curso que se está creando
        form.instance.profesor = self.request.user
        return super().form_valid(form)
    

from django.views.generic import TemplateView, View
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.models import User
from .models import Curso

# =====================================================================
# MÓDULO PRIVADO: ADMINISTRADOR
# =====================================================================

class PanelAdminView(UserPassesTestMixin, TemplateView):
    """
    Vista del Panel de Administración personalizado.
    Muestra los cursos y los usuarios registrados.
    """
    template_name = 'cursos/privado_admin_panel.html'

    def test_func(self):
        # Solo los superusuarios (administradores) pueden ver esta página
        return self.request.user.is_superuser

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Traemos todos los cursos y usuarios ordenados por fecha
        context['cursos'] = Curso.objects.all().order_by('-fecha_creacion')
        context['usuarios'] = User.objects.all().order_by('-date_joined')
        return context

class ToggleCursoEstadoView(UserPassesTestMixin, View):
    """
    Vista que procesa el botón de "Aprobar" o "Ocultar" un curso.
    """
    def test_func(self):
        return self.request.user.is_superuser

    def post(self, request, pk):
        curso = get_object_or_404(Curso, pk=pk)
        curso.activo = not curso.activo # Invierte el estado
        curso.save()
        return redirect('panel_admin')