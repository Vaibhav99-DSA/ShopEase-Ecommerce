import shutil
import tempfile
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from .models import Product

User = get_user_model()
TEMP_MEDIA_ROOT = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=TEMP_MEDIA_ROOT)
class AuthenticationTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(TEMP_MEDIA_ROOT, ignore_errors=True)
    def setUp(self):
        self.user_password = "ShopEase#Strong2026"
        self.existing_user = User.objects.create_user(
            username="existinguser",
            email="existing@example.com",
            password=self.user_password,
            first_name="Existing",
            last_name="User",
        )
        self.product = Product.objects.create(
            name="Ceramic Coffee Mug",
            description="Minimalist stoneware mug.",
            price=Decimal("499.00"),
            image=SimpleUploadedFile("mug.jpg", b"fake-image-content", content_type="image/jpeg"),
            category="home",
            stock=5,
        )

    def test_register_page_renders(self):
        response = self.client.get(reverse("register"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Create Account")

    def test_successful_registration_hashes_password_and_logs_in(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Aarav Sharma",
                "username": "aarav_s",
                "email": "Aarav@Example.com",
                "password": "StrongPassword!987",
                "confirm_password": "StrongPassword!987",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertRedirects(response, reverse("home"))

        user = User.objects.get(username="aarav_s")
        self.assertEqual(user.email, "aarav@example.com")
        self.assertEqual(user.first_name, "Aarav")
        self.assertEqual(user.last_name, "Sharma")
        self.assertNotEqual(user.password, "StrongPassword!987")
        self.assertTrue(user.check_password("StrongPassword!987"))
        self.assertTrue(response.wsgi_request.user.is_authenticated)

    def test_registration_requires_all_fields(self):
        response = self.client.post(reverse("register"), {})
        self.assertEqual(response.status_code, 200)
        form = response.context["form"]
        self.assertFalse(form.is_valid())
        for field in ("full_name", "username", "email", "password", "confirm_password"):
            self.assertIn(field, form.errors)

    def test_registration_rejects_duplicate_username_and_email(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Another Person",
                "username": "ExistingUser",
                "email": "EXISTING@example.com",
                "password": "StrongPassword!987",
                "confirm_password": "StrongPassword!987",
            },
        )
        self.assertEqual(response.status_code, 200)
        form = response.context["form"]
        self.assertIn("username", form.errors)
        self.assertIn("email", form.errors)

    def test_registration_rejects_weak_and_mismatched_passwords(self):
        response = self.client.post(
            reverse("register"),
            {
                "full_name": "Test User",
                "username": "weakpassuser",
                "email": "weak@example.com",
                "password": "123",
                "confirm_password": "456",
            },
        )
        self.assertEqual(response.status_code, 200)
        form = response.context["form"]
        self.assertIn("password", form.errors)
        self.assertIn("confirm_password", form.errors)
        self.assertFalse(User.objects.filter(username="weakpassuser").exists())

    def test_login_with_username_and_email(self):
        # Login with username
        res_user = self.client.post(
            reverse("login"),
            {"identifier": "existinguser", "password": self.user_password},
            follow=True,
        )
        self.assertRedirects(res_user, reverse("home"))
        self.assertTrue(res_user.wsgi_request.user.is_authenticated)

        # Logout via POST
        res_logout = self.client.post(reverse("logout"), follow=True)
        self.assertRedirects(res_logout, reverse("home"))
        self.assertFalse(res_logout.wsgi_request.user.is_authenticated)

        # Login with email (case-insensitive)
        res_email = self.client.post(
            reverse("login"),
            {"identifier": "EXISTING@example.com", "password": self.user_password},
            follow=True,
        )
        self.assertRedirects(res_email, reverse("home"))
        self.assertTrue(res_email.wsgi_request.user.is_authenticated)

    def test_login_rejects_invalid_password(self):
        response = self.client.post(
            reverse("login"),
            {"identifier": "existinguser", "password": "WrongPassword!123"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)
        self.assertContains(response, "Invalid username/email or password")

    def test_logout_requires_post_method(self):
        self.client.login(username="existinguser", password=self.user_password)
        response = self.client.get(reverse("logout"))
        self.assertEqual(response.status_code, 405)
        # User must still be logged in
        home_res = self.client.get(reverse("home"))
        self.assertTrue(home_res.wsgi_request.user.is_authenticated)

    def test_navbar_reflects_auth_state(self):
        logged_out_res = self.client.get(reverse("home"))
        self.assertContains(logged_out_res, reverse("login"))
        self.assertContains(logged_out_res, reverse("register"))
        self.assertNotContains(logged_out_res, reverse("logout"))

        self.client.login(username="existinguser", password=self.user_password)
        logged_in_res = self.client.get(reverse("home"))
        self.assertContains(logged_in_res, "existinguser")
        self.assertContains(logged_in_res, reverse("logout"))

    def test_session_cart_preserved_across_login_and_cart_works(self):
        # Add product to cart while anonymous
        add_res = self.client.post(
            reverse("add_to_cart", args=[self.product.id]),
            follow=True,
        )
        self.assertRedirects(add_res, reverse("cart"))
        self.assertContains(add_res, "Ceramic Coffee Mug")

        # Log in and verify cart item is preserved
        login_res = self.client.post(
            reverse("login"),
            {"identifier": "existinguser", "password": self.user_password},
            follow=True,
        )
        self.assertRedirects(login_res, reverse("home"))
        cart_res = self.client.get(reverse("cart"))
        self.assertContains(cart_res, "Ceramic Coffee Mug")

        # Remove item from cart
        rem_res = self.client.post(
            reverse("remove_from_cart", args=[self.product.id]),
            follow=True,
        )
        self.assertRedirects(rem_res, reverse("cart"))
        self.assertContains(rem_res, "Your cart is empty")

    def test_open_redirect_prevented_on_login(self):
        response = self.client.post(
            reverse("login"),
            {
                "identifier": "existinguser",
                "password": self.user_password,
                "next": "https://evil.example.com/phish",
            },
        )
        self.assertRedirects(response, reverse("home"))

    def test_csrf_enforced_on_login(self):
        csrf_client = Client(enforce_csrf_checks=True)
        response = csrf_client.post(
            reverse("login"),
            {"identifier": "existinguser", "password": self.user_password},
        )
        self.assertEqual(response.status_code, 403)
