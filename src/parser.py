import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list: list(TextNode) = []

    for node in old_nodes:
        if node.text_type is TextType.TEXT:
            split_node = node.text.split(delimiter)
            #if len(split_node) > 1 and len(split_node)%2 == 0:
            #    raise Exception("Invalid Markdown syntax")

            new_nodes: list[TextNode] = []
            for i in range(len(split_node)):
                if len(split_node[i]) > 1:
                    if i % 2:
                        new_nodes.append(TextNode(split_node[i], text_type))
                    else:
                        new_nodes.append(TextNode(split_node[i], TextType.TEXT))

            new_list.extend(new_nodes)
        else:
            new_list.append(node)
    return new_list

def extract_markdown_images(text: str):
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def extract_markdown_links(text: str):
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list: list[TextNode] = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_list.append(node)
            continue

        images = extract_markdown_images(node.text)
        if len(images) == 0:
            new_list.append(node)
            continue

        node_text = node.text
        for image in images:
            split_node = node_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(split_node[0]) > 0:
                new_list.append(TextNode(split_node[0], TextType.TEXT))
            new_list.append(TextNode(image[0], TextType.IMAGE, image[1]))

            node_text = split_node[1]

        if len(node_text) > 0:
            new_list.append(TextNode(node_text, TextType.TEXT))

    return new_list

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list: list[TextNode] = []
    for node in old_nodes:
        if node.text_type is not TextType.TEXT:
            new_list.append(node)
            continue

        links = extract_markdown_links(node.text)
        if len(links) == 0:
            new_list.append(node)
            continue

        node_text = node.text
        for link in links:
            split_node = node_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(split_node[0]) > 0:
                new_list.append(TextNode(split_node[0], TextType.TEXT))
            new_list.append(TextNode(link[0], TextType.LINK, link[1]))

            node_text = split_node[1]

        if len(node_text) > 0:
            new_list.append(TextNode(node_text, TextType.TEXT))

    return new_list

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
