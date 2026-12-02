"""Tests for the pure helpers in p.py (no Tk window needed)."""

import unittest
from unittest import mock

import p


class CalculateLoveTests(unittest.TestCase):
    def test_stays_in_percentage_range(self):
        for _ in range(500):
            value = p.calculate_love()
            self.assertIsInstance(value, int)
            self.assertGreaterEqual(value, 0)
            self.assertLessEqual(value, 100)

    def test_uses_inclusive_bounds(self):
        with mock.patch.object(p.random, "randint", return_value=0):
            self.assertEqual(p.calculate_love(), 0)
        with mock.patch.object(p.random, "randint", return_value=100):
            self.assertEqual(p.calculate_love(), 100)


class FormatResultTests(unittest.TestCase):
    def test_includes_both_names_and_percentage(self):
        self.assertEqual(p.format_result("Alice", "Bob", 42), "Alice + Bob: 42%")

    def test_zero_is_not_padded(self):
        self.assertEqual(p.format_result("A", "B", 0), "A + B: 0%")


if __name__ == "__main__":
    unittest.main()
