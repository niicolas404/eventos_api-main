from django.test import TestCase
from django.contrib.auth import get_user_model

from rest_framework.test import APITestCase
from .models import Evento



class ApiTests(APITestCase):
    def setUp(self):
        self.evento = Evento.objects.create(
            nombre="Feria", lugar="X", valor=1000, cupos=3
        )
        self.usuario = get_user_model().objects.create_user(
            username="ana", password="test-password"
        )

    def test_lista_eventos(self):
        r = self.client.get("/api/eventos/")
        self.assertEqual(r.status_code, 200)

    def test_crea_inscripcion(self):
        self.client.force_authenticate(user=self.usuario)
        datos = {"evento": self.evento.pk, "cantidad": 2}
        r = self.client.post("/api/inscripciones/", datos)
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["usuario"], self.usuario.pk)

    def test_rechaza_sin_cupos(self):
        self.client.force_authenticate(user=self.usuario)
        datos = {"evento": self.evento.pk, "cantidad": 4}
        r = self.client.post("/api/inscripciones/", datos)
        self.assertEqual(r.status_code, 400)

    def test_no_permite_eliminar(self):
        r = self.client.delete("/api/eventos/")
        self.assertEqual(r.status_code, 405)
