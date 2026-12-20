from pathlib import Path

from django.conf import settings
from unittest.mock import patch

from django.contrib.staticfiles import finders
from django.core.management import call_command
from django.db import DatabaseError
from django.test import SimpleTestCase, TestCase

from .models import ContactMessage


class BrandAndInteractionRegressionTests(SimpleTestCase):
    def _home_template(self):
        return (
            Path(settings.BASE_DIR)
            / "portfolio"
            / "templates"
            / "portfolio"
            / "home.html"
        ).read_text(encoding="utf-8")

    def _global_css(self):
        return (Path(settings.BASE_DIR) / "static_src" / "input.css").read_text(
            encoding="utf-8"
        )

    def test_logo_wordmark_has_theme_independent_contrast_outline(self):
        logo = (
            Path(settings.BASE_DIR)
            / "portfolio"
            / "static"
            / "portfolio"
            / "img"
            / "neuraldev_logo.svg"
        ).read_text(encoding="utf-8")

        self.assertIn('paint-order="stroke fill"', logo)
        self.assertIn('stroke="#0B1220"', logo)

    def test_home_does_not_use_mouse_driven_particle_effects(self):
        template = self._home_template()

        self.assertNotIn("neural-particle-field", template)
        self.assertNotIn("neural-particle-canvas", template)
        self.assertNotIn("pointermove", template)
        self.assertNotIn("maxParticles", template)

    def test_default_theme_matches_light_first_design(self):
        self.assertEqual(settings.LABB_SETTINGS["DEFAULT_THEME"], "nightly-light")

    def test_global_css_uses_calm_light_and_dark_themes(self):
        css = self._global_css()

        self.assertIn('name: "nightly-light"', css)
        self.assertIn('name: "nightly-dark"', css)
        self.assertNotIn(".neural-particle-canvas", css)

    def test_reveal_motion_respects_reduced_motion(self):
        css = self._global_css()

        self.assertIn("@media (prefers-reduced-motion: reduce)", css)
        self.assertIn(".js .reveal.is-visible", css)


class PortfolioTests(TestCase):
    def test_showcase_on_both_pages(self):
        call_command("seed_portfolio", verbosity=0)
        for path in ("/", "/projects/"):
            response = self.client.get(path)
            self.assertContains(response, "https://dumingag.com/")
            self.assertContains(response, "https://dacstartrucking.com/")
            self.assertContains(response, "MineSafe AI")
            self.assertContains(response, "/projects/minesafe-ai/")
            self.assertContains(response, "minesafe-ppe.jpg")
            for name in ("dumingag", "dashboard"):
                image = f"media/projects/{name}.webp"
                self.assertTrue(finders.find(str(Path(image))))
                self.assertContains(response, image)

    def test_studies_and_resume(self):
        from .studies import STUDIES

        call_command("seed_portfolio", verbosity=0)
        home = self.client.get("/")
        resume = "portfolio/Gerlan-Dorona-Resume.pdf"
        self.assertTrue(finders.find(resume))
        self.assertContains(home, resume)
        for slug, study in STUDIES.items():
            path = f"/projects/{slug}/"
            self.assertContains(home, path)
            response = self.client.get(path)
            self.assertContains(response, study["name"])
            assets = [image for image, _ in study["screens"]]
            if "video" in study:
                assets.append(study["video"])
            for filename in assets:
                self.assertContains(response, filename)
                self.assertTrue(finders.find(str(Path("media/projects") / filename)))
        self.assertEqual(self.client.get("/projects/unknown/").status_code, 404)

    @patch.dict("os.environ", {"VERCEL": "1"})
    def test_production_contact_offers_direct_email(self):
        response = self.client.get("/contact/")
        self.assertContains(response, "mailto:gerlandorona@gmail.com")
        self.assertNotContains(response, "/contact/submit/")

    def test_minesafe_demo(self):
        response = self.client.get("/projects/minesafe-ai/")
        self.assertContains(response, "<video")
        for filename in ("minesafe-ppe.jpg", "minesafe-underground.mp4", "minesafe-poster.png", "minesafe.webp"):
            asset = Path("media/projects") / filename
            self.assertTrue(finders.find(str(asset)))
            self.assertContains(response, asset.as_posix())

    def test_secondary_pages_link_back_to_home_sections(self):
        for path in ("/contact/", "/projects/"):
            response = self.client.get(path)
            for section in ("about", "experience", "skills"):
                self.assertContains(response, f'href="/#{section}"')
                self.assertNotContains(response, f'href="#{section}"')

    def test_contact_only_reports_success_after_saving(self):
        data = {"name": "Test", "email": "test@example.org", "message": "Project inquiry"}
        with patch.object(ContactMessage.objects, "create", side_effect=DatabaseError):
            for headers in ({}, {"HX-Request": "true"}):
                response = self.client.post("/contact/submit/", data, headers=headers)
                self.assertContains(response, "could not be saved")
                self.assertContains(response, data["message"])
        response = self.client.post("/contact/submit/", data, headers={"HX-Request": "true"})
        self.assertContains(response, "Message sent.")
        self.assertTrue(ContactMessage.objects.filter(**data).exists())
