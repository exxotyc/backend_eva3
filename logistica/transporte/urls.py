from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework.routers import DefaultRouter
from . import views
from .auth_views import LoginView, RefreshTokenView, LogoutView  # 🔒 Endpoints JWT

# --- Rutas API (DRF) ---
router = DefaultRouter()
router.register(r"vehiculos", views.VehiculoViewSet)
router.register(r"aeronaves", views.AeronaveViewSet)
router.register(r"clientes", views.ClienteViewSet)
router.register(r"cargas", views.CargaViewSet)
router.register(r"rutas", views.RutaViewSet)
router.register(r"conductores", views.ConductorViewSet)
router.register(r"pilotos", views.PilotoViewSet)
router.register(r"despachos", views.DespachoViewSet)

# --- Rutas del sistema (HTML) ---
urlpatterns = [
    # 🏠 Página principal (dashboard)
    path("", TemplateView.as_view(template_name="transporte/index.html"), name="index"),

    # 🔑 Página de inicio de sesión (renderiza el login visual)
    path("login/", views.login_view, name="login"),

    # 🌐 Páginas de entidades (interfaz HTML)
    path("vehiculos/", TemplateView.as_view(template_name="transporte/vehiculos.html")),
    path("aeronaves/", TemplateView.as_view(template_name="transporte/aeronaves.html")),
    path("clientes/", TemplateView.as_view(template_name="transporte/clientes.html")),
    path("cargas/", TemplateView.as_view(template_name="transporte/cargas.html")),
    path("rutas/", TemplateView.as_view(template_name="transporte/rutas.html")),
    path("conductores/", TemplateView.as_view(template_name="transporte/conductores.html")),
    path("pilotos/", TemplateView.as_view(template_name="transporte/pilotos.html")),
    path("despachos/", TemplateView.as_view(template_name="transporte/despachos.html")),

    # --- Rutas API REST ---
    path("api/", include(router.urls)),

    # --- Autenticación JWT ---
    path("api/token/", LoginView.as_view(), name="token_obtain_pair"),        # Obtener tokens (access + refresh)
    path("api/token/refresh/", RefreshTokenView.as_view(), name="token_refresh"),  # Refrescar token
    path("api/token/logout/", LogoutView.as_view(), name="token_logout"),     # Logout (blacklist)
]
