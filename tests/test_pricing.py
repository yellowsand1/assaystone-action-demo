import unittest
from pricing import discount

class PricingTest(unittest.TestCase):
    def test_ten_percent(self):
        self.assertEqual(discount(100), 90.0)

    def test_rounding(self):
        self.assertEqual(discount(9.99), 8.99)

if __name__ == "__main__":
    unittest.main()
