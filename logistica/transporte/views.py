from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from django.shortcuts import render
from .models import (
    Vehiculo, Aeronave, Conductor, Piloto, Cliente, Carga, Ruta, Despacho
)
from .serializers import (
    VehiculoSerializer, AeronaveSerializer, ConductorSerializer, PilotoSerializer,
    ClienteSerializer, CargaSerializer, RutaSerializer, DespachoSerializer
)

# ------------------------------------------------------------
# 🔹 VISTAS HTML (para renderizar las páginas del sistema)
# ------------------------------------------------------------

def index(request):
    """Renderiza el dashboard principal del sistema."""
    return render(request, "transporte/index.html")


def login_view(request):
    """Renderiza el formulario de inicio de sesión (JWT)."""
    return render(request, "transporte/login.html")


# ------------------------------------------------------------
# 🔹 CLASE BASE (para simplificar los ViewSets)
# ------------------------------------------------------------

class BaseModelViewSet(viewsets.ModelViewSet):
    """
    Clase base que heredan todos los ViewSets del proyecto.
    Protege todos los endpoints con autenticación JWT.
    """
    authentication_classes = [JWTAuthentication]  # ✅ Solo JWT
    permission_classes = [permissions.IsAuthenticated]  # ✅ Usuario debe estar autenticado


# ------------------------------------------------------------
# 🔹 VIEWSETS (CRUD API REST)
# ------------------------------------------------------------

class VehiculoViewSet(BaseModelViewSet):
    """CRUD para vehículos terrestres."""
    queryset = Vehiculo.objects.all().order_by("id")
    serializer_class = VehiculoSerializer


class AeronaveViewSet(BaseModelViewSet):
    """CRUD para aeronaves."""
    queryset = Aeronave.objects.all().order_by("id")
    serializer_class = AeronaveSerializer


class ClienteViewSet(BaseModelViewSet):
    """CRUD para clientes."""
    queryset = Cliente.objects.all().order_by("id")
    serializer_class = ClienteSerializer
    # 🔓 Si quisieras que los clientes sean visibles sin autenticación:
    # permission_classes = [permissions.AllowAny]


class CargaViewSet(BaseModelViewSet):
    """CRUD para cargas registradas."""
    queryset = Carga.objects.select_related("cliente").all().order_by("id")
    serializer_class = CargaSerializer


class RutaViewSet(BaseModelViewSet):
    """CRUD para rutas de transporte."""
    queryset = Ruta.objects.all().order_by("id")
    serializer_class = RutaSerializer


class ConductorViewSet(BaseModelViewSet):
    """CRUD para conductores terrestres."""
    queryset = Conductor.objects.select_related("vehiculo").all().order_by("id")
    serializer_class = ConductorSerializer


class PilotoViewSet(BaseModelViewSet):
    """CRUD para pilotos aéreos."""
    queryset = Piloto.objects.select_related("aeronave").all().order_by("id")
    serializer_class = PilotoSerializer


class DespachoViewSet(BaseModelViewSet):
    """CRUD para despachos (operaciones logísticas)."""
    queryset = Despacho.objects.select_related(
        "ruta", "carga", "vehiculo", "aeronave", "conductor", "piloto"
    ).all().order_by("id")
    serializer_class = DespachoSerializer

    # Acción personalizada para cambiar el estado desde el frontend
    @action(detail=True, methods=["post"])
    def cambiar_estado(self, request, pk=None):
        """
        Cambia el estado del despacho (Pendiente, En ruta, Completado, Cancelado).
        """
        despacho = self.get_object()
        estado = request.data.get("estado")

        # Validar que el estado exista en las opciones válidas
        if estado not in dict(Despacho.ESTADOS):
            return Response({"detail": "Estado no válido."}, status=400)

        despacho.estado = estado
        despacho.save()

        return Response({
            "detail": "Estado actualizado correctamente.",
            "nuevo_estado": despacho.estado
        }, status=200)
