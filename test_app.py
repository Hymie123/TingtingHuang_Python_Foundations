import unittest

from app import app


class AppRoutesTest(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Healthcare Insurance Insights", response.data)

    def test_findings_page(self):
        response = self.client.get("/findings")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Key Findings", response.data)

    def test_summary_api(self):
        response = self.client.get("/api/summary")
        data = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertIn("record_count", data)
        self.assertIn("descriptive_statistics", data)
        self.assertEqual(len(data["findings"]), 3)

    # TODO: add one additional meaningful test.
    def test_summary_has_four_correlations_and_two_charts(self):
        data = self.client.get("/api/summary").get_json()
        self.assertEqual(len(data["correlations"]), 4)
        self.assertEqual(len(data["charts"]), 2)


if __name__ == "__main__":
    unittest.main()
