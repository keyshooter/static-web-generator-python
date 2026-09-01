import unittest

from markdown_blocks import (
    BlockType,
    block_to_block_type,
    markdown_to_html_node,
)


class TestMardownBlocks(unittest.TestCase):
    def test_convert_text(self):
        blocks = [
            "# This is a header",
            "1. This is an ordered list list\n2. with items",
            "- This is a list\n- with items",
            "```\nThis is a code block\n```",
            ">This is a quote",
            "> Another quote",
            "## Another heading",
            "a paragraph"
        ]
        results = [block_to_block_type(block) for block in blocks]

        self.assertListEqual([
            BlockType.HEADING,
            BlockType.ORDERED_LIST,
            BlockType.UNORDERED_LIST,
            BlockType.CODE,
            BlockType.QUOTE,
            BlockType.QUOTE,
            BlockType.HEADING,
            BlockType.PARAGRAPH
        ], results)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_unordered_list(self):
        md = """
- This is
- a list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This is</li><li>a list</li></ul></div>"
        )

    def test_ordered_list(self):
        md = """
1. This is
2. an ordered list
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>This is</li><li>an ordered list</li></ol></div>"
        )

    def test_headers(self):
        md = """
# H1

## H2

### H3

#### H4

##### H5

###### H6

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>H1</h1><h2>H2</h2><h3>H3</h3><h4>H4</h4><h5>H5</h5><h6>H6</h6></div>"
        )

    def test_blockquote(self):
        md = """
> This is a quote
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote><p>This is a quote</p></blockquote></div>"
        )

    def test_unordered_styled_list(self):
        md = """
- This _is_
- a **styled list**
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>This <i>is</i></li><li>a <b>styled list</b></li></ul></div>"
        )


if __name__ == "__main__":
    unittest.main()
