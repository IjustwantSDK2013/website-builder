import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestTextNode(unittest.TestCase):
    def test_props_to_html(self):
        node1 = HTMLNode()
        node2 = HTMLNode("p", "This is text.")
        node3 = HTMLNode("p", "This is text.", [node1, node2], {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        self.assertEqual(node3.props_to_html(), ' href="https://www.google.com" target="_blank"')

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Hello world!", {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        self.assertEqual(node.to_html(), '<a href="https://www.google.com" target="_blank">Hello world!</a>')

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

    def test_to_html_with_grandchildren_link(self):
        grandchild_node = LeafNode("a", "grandchild", {
            "href": "https://www.google.com",
            "target": "_blank",
        })
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
             parent_node.to_html(),
            '<div><span><a href="https://www.google.com" target="_blank">grandchild</a></span></div>',
        )


if __name__ == "__main__":
    unittest.main()
