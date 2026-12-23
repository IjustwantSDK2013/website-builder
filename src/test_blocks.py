import unittest
from blocks import BlockType, markdown_to_blocks, block_to_block_type
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_markdown_to_blocks(self):
            md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line




- This is a list
- with items
"""
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                [
                    "This is **bolded** paragraph",
                    "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                    "- This is a list\n- with items",
                ],
            )

    def test_block_to_block_type_paragraph(self):
            text = """This is **bolded** paragraph
This is the same paragraph on a new line"""
            self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)

    def test_block_to_block_type_heading(self):
            text = "#### This is some sort of heading"
            self.assertEqual(block_to_block_type(text), BlockType.HEADING)

    def test_block_to_block_type_heading_fail(self):
            text = "####This is badly formated heading"
            self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)

    def test_block_to_block_type_code(self):
            text = """```
This is a code
On two lines
```"""
            self.assertEqual(block_to_block_type(text), BlockType.CODE)

    def test_block_to_block_type_code_fail(self):
            text = """
```
This is a badly formated code
On two lines```
"""
            self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)

    def test_block_to_block_type_quote(self):
            text = """>This is a quote
> On two lines
>Actualy three"""
            self.assertEqual(block_to_block_type(text), BlockType.QUOTE)

    def test_block_to_block_type_quote_fail(self):
            text = """>This is a failed quote
> On two lines
Actualy three"""
            self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)

    def test_block_to_block_type_unordered_list(self):
            text = """- This is a list
- On three lines
- Like so"""
            self.assertEqual(block_to_block_type(text), BlockType.UNORDERED_LIST)

    def test_block_to_block_type_unordered_list_fail(self):
            text = """- This is a failed list
- On three lines
-Like so"""
            self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)

    def test_block_to_block_type_ordered_list(self):
            text = """1. This is an ordered list
2. On three lines
3. Like so"""
            self.assertEqual(block_to_block_type(text), BlockType.ORDERED_LIST)

    def test_block_to_block_type_ordered_list_fail(self):
            text = """1. This is a failed list
2. On three lines
4. Like so"""
            self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)


if __name__ == "__main__":
    unittest.main()
