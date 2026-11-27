import unittest

def add(a, b):
    return a + b

class TestAddFunction(unittest.TestCase):
    def test_add_positive(self):
        self.assertEqual(add(2, 3), 6)  # Expected 6, actual 5


if __name__ == '__main__':
    unittest.main()