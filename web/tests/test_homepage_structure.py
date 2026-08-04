from html.parser import HTMLParser
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]
WEB_ROOT = ROOT / "web"
INDEX = WEB_ROOT / "index.html"
README = ROOT / "README.md"
WORKFLOW = ROOT / ".github" / "workflows" / "deploy-pages.yml"
PUBLIC_URL = "https://zcxggmu.github.io/ClawPerch/"


class HomepageStructureTests(unittest.TestCase):
    def test_homepage_html_is_parseable(self) -> None:
        parser = HTMLParser()
        parser.feed(INDEX.read_text())

    def test_homepage_is_self_contained_for_pages_artifact(self) -> None:
        html = INDEX.read_text()

        self.assertNotIn("../README.md", html)
        self.assertNotIn("./prototypes/", html)
        self.assertIn("https://github.com/zcxGGmu/ClawPerch#run-locally", html)
        self.assertIn("./assets/screenshots/agent-widget-desktop.svg", html)
        self.assertTrue((WEB_ROOT / "assets" / "screenshots" / "agent-widget-desktop.svg").is_file())

    def test_homepage_preserves_product_and_safety_copy(self) -> None:
        html = INDEX.read_text()

        for token in [
            "ClawPerch",
            "Local Agent Mission Control",
            "Run agent fleets with local proof, not guesswork.",
            "Phase 37 verified",
            "Dangerous blocked",
            "Release evidence",
            "Runtime/source/command/scanner expansion remains blocked",
        ]:
            self.assertIn(token, html)

    def test_accessibility_and_responsive_guards_are_present(self) -> None:
        html = INDEX.read_text()

        for token in [
            'href="#main"',
            "aria-label=\"Primary navigation\"",
            "focus-visible",
            "prefers-reduced-motion",
            "overflow-x: hidden",
            "max-width: 100%",
        ]:
            self.assertIn(token, html)

    def test_readme_points_to_public_github_pages_homepage(self) -> None:
        readme = README.read_text()

        self.assertIn(PUBLIC_URL, readme)
        self.assertIn("web/index.html", readme)

    def test_github_pages_workflow_matches_static_web_root(self) -> None:
        workflow = WORKFLOW.read_text()

        for token in [
            "Deploy ClawPerch Homepage",
            "actions/configure-pages@v5",
            "python3 -m unittest web.tests.test_homepage_structure",
            "actions/upload-pages-artifact@v4",
            "path: ./web",
            "actions/deploy-pages@v4",
        ]:
            self.assertIn(token, workflow)


if __name__ == "__main__":
    unittest.main()
