import unittest

from hello import hello


class HelloTest(unittest.TestCase):
    def test_default(self):
        self.assertEqual(hello(), "Hello, world!")

    def test_with_name(self):
        self.assertEqual(hello("Danish"), "Hello, Danish!")


if __name__ == "__main__":
    unittest.main()
