import os
import subprocess
import sys
from unittest import mock

from django.conf import settings
from django.core.management import call_command
from django.test import SimpleTestCase, TestCase


class PageTests(TestCase):
    def test_home(self):
        self.assertContains(self.client.get("/"), "Create account")

    def test_health(self):
        self.assertEqual(self.client.get("/healthz").json(), {"status": "ok"})
        with mock.patch("pages.views.connection.cursor", side_effect=OSError):
            self.assertEqual(self.client.get("/healthz").status_code, 503)

    def test_no_migration_was_forgotten(self):
        call_command("makemigrations", check=True, dry_run=True, verbosity=0)


class ProductionSettingsTests(SimpleTestCase):
    def check(self, **extra):
        env = {k: v for k, v in os.environ.items() if k not in ("DEBUG", "SECRET_KEY")} | {"DEBUG": "0"} | extra
        return subprocess.run([sys.executable, "manage.py", "check", "--deploy", "--fail-level", "ERROR"],
                              cwd=settings.BASE_DIR, env=env, capture_output=True, text=True)

    def test_refuses_to_start_without_a_secret_key(self):
        result = self.check()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Set SECRET_KEY", result.stderr)

    def test_starts_with_one(self):
        self.assertEqual(self.check(SECRET_KEY="x" * 60 + "abcdefg").returncode, 0)
