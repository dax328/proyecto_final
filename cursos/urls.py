from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

urlpatterns = [
    # Módulo Público
    path('', views.CatalogoCursosView.as_view(), name='catalogo'),
    path('curso/<int:pk>/', views.CursoDetalleView.as_view(), name='detalle_curso'),
    path('registro/', views.RegistroView.as_view(), name='registro'),
    path('login/', LoginView.as_view(template_name='cursos/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='catalogo'), name='logout'),
    path('admin-panel/', views.PanelAdminView.as_view(), name='panel_admin'),
    path('admin-panel/curso/<int:pk>/toggle/', views.ToggleCursoEstadoView.as_view(), name='toggle_curso'),

    # Módulo Privado 1: Estudiante
    path('mi-panel/', views.PanelEstudianteView.as_view(), name='panel_estudiante'),
    
    # Módulo Privado 2: Profesor
    path('profesor/', views.PanelProfesorView.as_view(), name='panel_profesor'),
    path('profesor/crear-curso/', views.CrearCursoView.as_view(), name='crear_curso'),
    


]