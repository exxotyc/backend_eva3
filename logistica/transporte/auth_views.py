from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.views import APIView

# Login (Obtener Token)
class LoginView(TokenObtainPairView):
    """
    Autenticación con JWT: devuelve access y refresh token.
    """
    permission_classes = [permissions.AllowAny]

# Refrescar Token
class RefreshTokenView(TokenRefreshView):
    """
    Permite obtener un nuevo access token usando el refresh token.
    """
    permission_classes = [permissions.AllowAny]

# Logout (Invalidar Token manualmente si usas blacklist)
class LogoutView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        try:
            # Si usas blacklist
            from rest_framework_simplejwt.tokens import RefreshToken
            token = RefreshToken(request.data["refresh"])
            token.blacklist()
            return Response({"detail": "Sesión cerrada correctamente"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response({"error": "Token inválido o ausente"}, status=status.HTTP_400_BAD_REQUEST)
