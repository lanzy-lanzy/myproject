from pathlib import Path

from django.conf import settings
from django.test import SimpleTestCase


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
