import unittest

def add(a, b):
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Both arguments must be numbers")
    return a + b

class TestAddFunction(unittest.TestCase):
    def test_add_fails_when_not_numbers(self):
        with self.assertRaises(TypeError):
            add("a", True)

if __name__ == '__main__':
    unittest.main()