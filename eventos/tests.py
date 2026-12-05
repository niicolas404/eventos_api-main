from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from .models import Evento, Inscripcion


class ApiTests(APITestCase):
    def setUp(self):
        self.evento = Evento.objects.create(
            nombre="Feria", lugar="X", valor=1000, cupos=3
        )
        self.ana = User.objects.create_user("ana", password="Inacap.2026")
        self.beto = User.objects.create_user("beto", password="Inacap.2026")

    def autenticar(self, usuario):
        token = self.client.post(
            "/api/token/", {"username": usuario, "password": "Inacap.2026"}
        ).data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_eventos_son_publicos(self):
        r = self.client.get("/api/eventos/")
        self.assertEqual(r.status_code, 200)

    def test_inscripciones_piden_token(self):
        r = self.client.get("/api/inscripciones/")
        self.assertEqual(r.status_code, 401)

    def test_inscripcion_queda_a_nombre_del_token(self):
        self.autenticar("ana")
        r = self.client.post("/api/inscripciones/", {"evento": self.evento.pk})
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.data["usuario"], "ana")

    def test_no_ve_inscripciones_ajenas(self):
        Inscripcion.objects.create(usuario=self.beto, evento=self.evento)
        self.autenticar("ana")
        r = self.client.get("/api/inscripciones/")
        self.assertEqual(len(r.data), 0)
