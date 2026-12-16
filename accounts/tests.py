from django.core import mail
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from .models import User

GOOD = {"first_name": "Ada", "email": "ada@example.com", "password1": "a-long-phrase-9", "password2": "a-long-phrase-9"}


class AccountTests(TestCase):
    def test_sign_up_logs_you_in(self):
        response = self.client.post(reverse("signup"), GOOD, follow=True)
        self.assertContains(response, "Welcome, Ada")
        self.assertTrue(response.context["user"].is_authenticated)

    def test_same_email_in_another_case_is_refused(self):
        User.objects.create_user("ada@example.com", "x")
        response = self.client.post(reverse("signup"), {**GOOD, "email": "ADA@example.com"})
        self.assertContains(response, "already has an account")
        with self.assertRaises(IntegrityError), transaction.atomic():
            User.objects.create_user("Ada@example.com", "x")

    def test_log_in_ignores_email_case(self):
        User.objects.create_user("ada@example.com", "a-long-phrase-9")
        self.assertTrue(self.client.login(username="ADA@example.com", password="a-long-phrase-9"))

    def test_weak_password_is_refused(self):
        self.client.post(reverse("signup"), {**GOOD, "password1": "password", "password2": "password"})
        self.assertFalse(User.objects.exists())

    def test_password_reset_sends_an_email(self):
        User.objects.create_user("ada@example.com", "a-long-phrase-9")
        self.client.post(reverse("password_reset"), {"email": "ada@example.com"})
        self.assertEqual(len(mail.outbox), 1)

    def test_admin_pages_work_without_a_username(self):
        admin = User.objects.create_superuser("root@example.com", "x")
        self.client.force_login(admin)
        for url in (reverse("admin:accounts_user_changelist"), reverse("admin:accounts_user_add"),
                    reverse("admin:accounts_user_change", args=[admin.pk])):
            self.assertEqual(self.client.get(url).status_code, 200)
