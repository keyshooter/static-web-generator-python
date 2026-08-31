import unittest

from textnode import (
    TextNode, 
    TextType,
)
from textnode_operations import split_nodes_delimiter


class TestTextNodeOperations(unittest.TestCase):
    def test_bold_inline(self):
        node = TextNode("This is **bold** text", TextType.TEXT)
        results = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(len(results), 3)
        self.assertEqual(results[1].text_type, TextType.BOLD)

    def test_code_inline(self):
        node = TextNode("This is `code` text", TextType.TEXT)
        results = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(len(results), 3)
        self.assertEqual(results[1].text_type, TextType.CODE)


if __name__ == "__main__":
    unittest.main()
