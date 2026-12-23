import unittest
from main import extract_title


class TestTextNode(unittest.TestCase):
    def test_title(self):
        markdown = """
# Title
And some text
"""

        self.assertEqual(extract_title(markdown), "Title")


if __name__ == "__main__":
    unittest.main()
