"""Automated tests for Suruthi Manju Venkatesh's Festive B.Des Portfolio."""

import os
import tempfile
import unittest

import app as portfolio_app


class PortfolioAppTestCase(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_data_dir = portfolio_app.DATA_DIR
        self.original_messages_file = portfolio_app.MESSAGES_FILE

        portfolio_app.DATA_DIR = self.temp_dir.name
        portfolio_app.MESSAGES_FILE = os.path.join(self.temp_dir.name, "messages.txt")
        portfolio_app.app.config["TESTING"] = True
        self.client = portfolio_app.app.test_client()

    def tearDown(self):
        portfolio_app.DATA_DIR = self.original_data_dir
        portfolio_app.MESSAGES_FILE = self.original_messages_file
        self.temp_dir.cleanup()

    def test_homepage_contains_name_christmas_and_bdes_content(self):
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        html = res.get_data(as_text=True)
        for text in [
            "Suruthi Manju Venkatesh",
            "B.Des in Product Design",
            "xmas-tree-svg",
            "snowCanvas",
            "gift-btn",
            "Design Portfolio",
            "Design Journal",
            "Leadership &amp; Service",
            "B.Des Prep &amp; Recognition",
            "Design Toolkit",
        ]:
            self.assertIn(text, html)

    def test_project_detail_pages_render(self):
        for project in portfolio_app.PROFILE["projects"]:
            res = self.client.get(f"/projects/{project['slug']}")
            self.assertEqual(res.status_code, 200)
            self.assertIn(project["title"], res.get_data(as_text=True))

    def test_essay_detail_pages_render(self):
        for essay in portfolio_app.PROFILE["essays"]:
            res = self.client.get(f"/writing/{essay['slug']}")
            self.assertEqual(res.status_code, 200)
            self.assertIn(essay["title"], res.get_data(as_text=True))

    def test_resume_page_renders(self):
        res = self.client.get("/resume")
        self.assertEqual(res.status_code, 200)
        html = res.get_data(as_text=True)
        self.assertIn("Suruthi Manju Venkatesh", html)
        self.assertIn("Print / Save as PDF", html)

    def test_api_portfolio_returns_valid_json(self):
        res = self.client.get("/api/portfolio")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["name"], "Suruthi Manju Venkatesh")
        self.assertEqual(len(data["projects"]), 4)
        self.assertEqual(len(data["essays"]), 3)

    def test_404_pages_use_branded_template(self):
        for path in ["/projects/missing", "/writing/missing", "/nope"]:
            res = self.client.get(path)
            self.assertEqual(res.status_code, 404)
            self.assertIn("wandered off the syllabus", res.get_data(as_text=True))

    def test_contact_validation_rejects_invalid_email(self):
        res = self.client.post(
            "/contact",
            data={
                "name": "Prof. Nair",
                "email": "invalid",
                "topic": "B.Des Admissions / Portfolio Review",
                "message": "Loved your festive product design portfolio!",
            },
            follow_redirects=True,
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn("valid email address", res.get_data(as_text=True))
        self.assertFalse(os.path.exists(portfolio_app.MESSAGES_FILE))

    def test_contact_submission_persists_and_flashes_success(self):
        res = self.client.post(
            "/contact",
            data={
                "name": "Prof. Priya Nair",
                "email": "priya@designschool.edu",
                "topic": "B.Des Admissions / Portfolio Review",
                "message": "Wonderful EcoSip and FoldKit concepts — happy holidays!",
            },
            follow_redirects=True,
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn("Message Sent!", res.get_data(as_text=True))
        with open(portfolio_app.MESSAGES_FILE, "r", encoding="utf-8") as fh:
            saved = fh.read()
        self.assertIn("Prof. Priya Nair", saved)
        self.assertIn("FoldKit", saved)

    def test_static_assets_referenced_in_profile_exist(self):
        static_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
        for project in portfolio_app.PROFILE["projects"]:
            img_path = os.path.join(static_dir, project["image"])
            self.assertTrue(os.path.isfile(img_path), f"Missing {img_path}")


if __name__ == "__main__":
    unittest.main()
