import unittest

from app import app
from app.logic import calculate_interaction_pollution


class CalculationBehaviorTests(unittest.TestCase):
    def test_existing_calculation_formula_is_preserved(self):
        # This checks implementation behavior, not scientific validity.
        input_side = 1000 * 0.45 * 1.46 * 0.35 * (1 / 1000)
        low, high = calculate_interaction_pollution(
            1000, "GPT-4o (Medium)", "Germany"
        )
        self.assertAlmostEqual(low, input_side * 4)
        self.assertAlmostEqual(high, input_side * 10)

    def test_unknown_model_and_region_keep_existing_fallbacks(self):
        # Existing behavior assigns unknown models to the large tier and unknown
        # regions to the USA factor/PUE. This test documents, not endorses, it.
        expected_input_side = 10 * 0.80 * 1.58 * 0.85 * (1 / 1000)
        low, high = calculate_interaction_pollution(10, "unknown", "unknown")
        self.assertAlmostEqual(low, expected_input_side * 4)
        self.assertAlmostEqual(high, expected_input_side * 10)


class FlaskRouteTests(unittest.TestCase):
    def setUp(self):
        app.config.update(TESTING=True)
        self.client = app.test_client()

    def test_index_and_static_assets_resolve(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn(b"js/app.js", page.data)
        self.assertIn(b"css/styles.css", page.data)
        self.assertEqual(self.client.get("/static/js/app.js").status_code, 200)
        self.assertEqual(self.client.get("/static/css/styles.css").status_code, 200)

    def test_calculate_endpoint_preserves_response_shape(self):
        response = self.client.post(
            "/api/calculate",
            json={"prompt_text": "", "model": "GPT-4o (Medium)", "region": "Germany"},
        )
        self.assertEqual(response.status_code, 200)
        result = response.get_json()
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["tokens"], 0)
        self.assertIn("co2_range", result)
        self.assertIn("car_range", result)
        self.assertEqual(set(result["projections"]), {"mo1", "mo6", "yr1", "yr5"})
        self.assertEqual(len(result["slopes"]), 3)


if __name__ == "__main__":
    unittest.main()
