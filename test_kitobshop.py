import unittest

from kitobshop import total_with_discount


class TotalWithDiscountTests(unittest.TestCase):
    def test_applies_discount_to_subtotal(self):
        self.assertEqual(total_with_discount(100_000, 15), 85_000)

    def test_zero_discount_keeps_subtotal(self):
        self.assertEqual(total_with_discount(42_000), 42_000)

    def test_rejects_discount_over_100_percent(self):
        with self.assertRaises(ValueError):
            total_with_discount(10_000, 101)


if __name__ == "__main__":
    unittest.main()
