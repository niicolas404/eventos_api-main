from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from eventos.api import EventoViewSet, InscripcionViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


router = DefaultRouter()
router.register("eventos", EventoViewSet)
router.register("inscripciones", InscripcionViewSet, basename="inscripcion")


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include(router.urls)),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtener"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_renovar"),
]
