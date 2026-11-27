import unittest

def add(a, b):
    return a + b


class TestAddFunction(unittest.TestCase):

    def test_add_fails_when_not_numbers(self):
        with self.assertRaises(TypeError):
            add("a", "b")


if __name__ == '__main__':
    unittest.main()