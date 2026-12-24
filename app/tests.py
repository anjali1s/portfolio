from unittest.mock import patch

from django.db import DatabaseError
from django.test import Client, TestCase
from django.urls import reverse

from .models import Contact

VALID = {"name": "Test User", "email": "t@example.com", "phone": "+91 98765 43210",
         "subject": "Hello", "message": "A message long enough."}


class SiteTests(TestCase):
    def test_pages(self):
        for url in ["/", "/contact/", "/project/hercare/", "/project/exam-system/", "/project/task-api/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)
        self.assertEqual(self.client.get("/project/nope/").status_code, 404)

    def test_valid_submission_saves_and_notifies_once(self):
        response = self.client.post(reverse("contact"), VALID, follow=True)
        self.assertRedirects(response, reverse("contact"))
        self.assertContains(response, "Message sent", count=1)
        self.assertEqual(Contact.objects.count(), 1)
        self.assertNotContains(self.client.get(reverse("contact")), "Message sent")

    def test_invalid_values_are_rejected(self):
        for field, value in [("name", "123"), ("email", "bad"), ("phone", "++--"),
                             ("subject", ""), ("message", "x" * 501)]:
            response = self.client.post(reverse("contact"), {**VALID, field: value})
            self.assertIn(field, response.context["form"].errors, field)
            self.assertNotContains(response, "Message sent")
        self.assertEqual(Contact.objects.count(), 0)

    def test_database_failure(self):
        with patch("app.forms.ContactForm.save", side_effect=DatabaseError), self.assertLogs("app.views"):
            response = self.client.post(reverse("contact"), VALID)
        self.assertContains(response, "could not be saved")
        self.assertNotContains(response, "Message sent")

    def test_csrf_enforced(self):
        response = Client(enforce_csrf_checks=True).post(reverse("contact"), VALID)
        self.assertEqual(response.status_code, 403)
