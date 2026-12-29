from django.contrib.auth.models import User
from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

from enquiries.models import Enquiry


class Week2Tests(TestCase):
    PUBLIC_PAGES = [
        "core:index",
        "core:about",
        "core:activities",
        "core:contact",
        "services:index",
        "products:index",
        "enquiries:index",
    ]

    def test_public_pages_load_with_navigation_and_ctas(self):
        for name in self.PUBLIC_PAGES:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, 'href="/"')
                self.assertContains(response, reverse("core:about"))
                self.assertContains(response, reverse("services:index"))
                self.assertContains(response, reverse("core:activities"))
                self.assertContains(response, reverse("core:contact"))
                self.assertContains(response, reverse("products:index"))
                self.assertContains(response, reverse("enquiries:index"))

    def test_public_pages_have_real_content_and_no_placeholders(self):
        for name in ["core:index", "core:about", "core:activities", "core:contact", "services:index"]:
            with self.subTest(page=name):
                response = self.client.get(reverse(name))
                html = response.content.decode()
                self.assertNotIn("[Add", html)
                self.assertNotIn("[Activity", html)
                self.assertNotIn("[Service", html)
                self.assertNotIn("[company", html)
                self.assertContains(response, "View products")
                self.assertContains(response, "Submit an enquiry")

    def test_static_assets_exist(self):
        for asset in [
            "css/style.css",
            "images/hero-pharma.svg",
            "images/company-facility.svg",
            "images/healthcare-services.svg",
        ]:
            with self.subTest(asset=asset):
                self.assertIsNotNone(finders.find(asset))

    def test_unknown_route_returns_404(self):
        response = self.client.get("/nonexistent-page/")
        self.assertEqual(response.status_code, 404)

    def test_valid_enquiry_is_saved(self):
        data = {"name": "Asha", "email": "asha@example.com", "message": "Hello"}
        response = self.client.post(reverse("enquiries:index"), data)
        self.assertRedirects(response, reverse("enquiries:index"))
        self.assertEqual(Enquiry.objects.count(), 1)

    def test_invalid_enquiry_is_rejected(self):
        data = {"name": "", "email": "wrong", "message": "   "}
        response = self.client.post(reverse("enquiries:index"), data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Enquiry.objects.count(), 0)

    def test_dashboard_is_staff_only(self):
        url = reverse("administration:index")
        self.assertEqual(self.client.get(url).status_code, 302)

        non_staff = User.objects.create_user("viewer", password="secret", is_staff=False)
        self.client.force_login(non_staff)
        self.assertEqual(self.client.get(url).status_code, 302)

        staff = User.objects.create_user("boss", password="secret", is_staff=True)
        self.client.force_login(staff)
        self.assertEqual(self.client.get(url).status_code, 200)
