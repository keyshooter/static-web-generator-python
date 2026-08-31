import unittest
from htmlnode import (
    HTMLNode,
    LeafNode,
    ParentNode,
)


class TestHTMLNode(unittest.TestCase):
    def test_props(self):
        node = HTMLNode("a", "link", None, {"href": "https://www.boot.dev/", "target": "_blank"})
        result = node.props_to_html()
        expected = ' href="https://www.boot.dev/" target="_blank"'
        self.assertEqual(expected, result)

    def test_children(self):
        node = HTMLNode("a", "link", None, {"href": "https://www.boot.dev/", "target": "_blank"})
        parent = HTMLNode("div", None, [node], {"style": "background-color:gray"})
        self.assertCountEqual(parent.children, [node])

    def test_repr(self):
        node = HTMLNode("div", None, None, {"style": "background-color:gray"})
        result = str(node)
        self.assertIn("HTMLNode", result)


class TestLeafNode(unittest.TestCase):
    def test_to_html(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_to_html_props(self):
        node = LeafNode("p", "Hello, world!", {"class": "big-text"})
        self.assertEqual(node.to_html(), '<p class="big-text">Hello, world!</p>')
    
    def test_to_str(self):
        node = LeafNode("p", "Hello, world!", {"class": "big-text"})
        self.assertEqual(str(node), "LeafNode(p, Hello, world!, {'class': 'big-text'})")


class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_to_html_with_children_with_props(self):
        child_node = LeafNode("span", "child", {"class": "child"})
        parent_node = ParentNode("div", [child_node], {"class": "parent"})
        self.assertEqual(parent_node.to_html(), '<div class="parent"><span class="child">child</span></div>')


if __name__ == "__main__":
    unittest.main()
