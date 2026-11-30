import unittest
from pricing import discount

class PricingTest(unittest.TestCase):
    def test_ten_percent(self):
        self.assertEqual(discount(100), 90.0)

if __name__ == "__main__":
    unittest.main()
