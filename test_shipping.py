import unittest

from shipping import shipping


class ShippingTests(unittest.TestCase):
    def test_small_order(self):
        self.assertEqual(shipping(2000), "paid")

    def test_large_order(self):
        self.assertEqual(shipping(8000), "free")
