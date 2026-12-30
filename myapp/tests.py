from django.test import TestCase
from django.contrib.auth.models import User
from .models import Task


class BoardTest(TestCase):
    def test_board(self):
        self.assertEqual(self.client.get("/").status_code, 302)
        data = dict(username="demo", password="sample-crew-937!")
        self.client.post(
            "/register/",
            dict(
                username="demo",
                email="demo@example.com",
                password1=data["password"],
                password2=data["password"],
            ),
        )
        self.client.post("/login/", data)
        self.client.post("/", {"title": "Report"})
        self.assertContains(self.client.get("/"), "Report")
        self.client.post("/change/1/")
        self.assertTrue(Task.objects.get().done)
        self.client.force_login(User.objects.create_user("other"))
        self.assertEqual(
            self.client.post("/change/1/", {"action": "delete"}).status_code, 404
        )
        self.assertNotContains(self.client.get("/"), "Report")
