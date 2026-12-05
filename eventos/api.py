from rest_framework import mixins, viewsets
from .models import Evento, Inscripcion
from .serializers import EventoSerializer, InscripcionSerializer


class EventoViewSet(mixins.ListModelMixin,
                    mixins.CreateModelMixin,
                    viewsets.GenericViewSet):
    queryset = Evento.objects.filter(activo=True)
    serializer_class = EventoSerializer


class InscripcionViewSet(mixins.ListModelMixin,
                         mixins.CreateModelMixin,
                         viewsets.GenericViewSet):
    queryset = Inscripcion.objects.all()
    serializer_class = InscripcionSerializer