from htmlnode import HTMLNode, LeafNode, ParentNode
from blocks import BlockType, markdown_to_blocks, block_to_block_type
from textnode import TextNode, TextType, text_node_to_html_node
from parser import text_to_textnodes


def text_to_children(text: str) -> list[HTMLNode]:
    nodes = text_to_textnodes(text)
    children = []
    for node in nodes:
        html_node = text_node_to_html_node(node)
        children.append(html_node)
    return children

def block_to_html_node(block: str, type: BlockType):
    match type:
        case BlockType.PARAGRAPH:
            lines = block.split("\n")
            text = " ".join(lines)
            return ParentNode("p", text_to_children(text))

        case BlockType.HEADING:
            count = 0
            for char in block[:6]:
                if char != "#":
                    break
                count += 1
            text = block.lstrip("# ")
            return ParentNode(f"h{count}", text_to_children(text))

        case BlockType.QUOTE:
            lines = block.split("\n")
            entries = []
            for line in lines:
                entries.append(line.lstrip("> "))
            text = " ".join(entries)
            return ParentNode("blockquote", text_to_children(text))

        case BlockType.CODE:
            text = block[4:-3]
            node = TextNode(text, TextType.TEXT)
            child = text_node_to_html_node(node)
            return ParentNode("pre", [ParentNode("code", [child])])

        case BlockType.UNORDERED_LIST:
            lines = block.split("\n")
            nodes = []
            for line in lines:
                text = line[2:]
                nodes.append(ParentNode("li", text_to_children(text)))
            return ParentNode("ul", nodes)

        case BlockType.ORDERED_LIST:
            lines = block.split("\n")
            nodes = []
            for line in lines:
                text = line.lstrip("0123456789. ")
                nodes.append(ParentNode("li", text_to_children(text)))
            return ParentNode("ol", nodes)

        case _:
            raise Exception("Invalid block type")

def markdown_to_html_node(markdown: str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        new_node = block_to_html_node(block, block_to_block_type(block))
        children.append(new_node)
    return ParentNode("div", children, None)
