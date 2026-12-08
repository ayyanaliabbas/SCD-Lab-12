import unittest
from calculator import addition, subtraction, multiplication


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(addition(10, 5), 15)
        self.assertEqual(addition(20, 30), 50)

    def test_subtraction(self):
        self.assertEqual(subtraction(10, 5), 5)
        self.assertEqual(subtraction(20, 30), -10)

    def test_multiplication(self):
        self.assertEqual(multiplication(10, 5), 50)
        self.assertEqual(multiplication(4, 3), 12)


if __name__ == "__main__":
    unittest.main()
