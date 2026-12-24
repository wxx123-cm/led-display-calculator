import unittest

from led_calculator import calculate_display


class CalculateDisplayTest(unittest.TestCase):
    def test_basic_spec(self):
        spec = calculate_display(4.8, 2.7, 2.5)
        self.assertEqual(spec.resolution_x, 1920)
        self.assertEqual(spec.resolution_y, 1080)
        self.assertEqual(spec.total_pixels, 1920 * 1080)
        self.assertEqual(spec.area_sqm, 12.96)

    def test_cabinets_and_power(self):
        spec = calculate_display(
            4.8,
            2.7,
            2.5,
            cabinet_width_mm=640,
            cabinet_height_mm=480,
            power_w_per_sqm=600,
        )
        self.assertEqual(spec.cabinet_columns, 8)
        self.assertEqual(spec.cabinet_rows, 6)
        self.assertEqual(spec.cabinet_count, 48)
        self.assertEqual(spec.estimated_max_power_w, 7776)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            calculate_display(0, 2.7, 2.5)


if __name__ == "__main__":
    unittest.main()
