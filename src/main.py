from textnode import TextNode, TextType
from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown_to_blocks import markdown_to_html_node
import os, shutil, sys

def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    for line in lines:
        if len(line) > 0 and line[0] == "#":
            return line.lstrip("# ")
    raise Exception("No title")

def copy_to_public() -> None:
    public_dir = 'docs'
    static_dir = 'static'

    if os.path.exists(public_dir) == False:
        os.mkdir(public_dir)

    for filename in os.listdir(public_dir):
        file_path = os.path.join(public_dir, filename)
        try:
            if os.path.isfile(file_path):
                os.remove(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print(f"Failed to delete {file_path}. Exception: {e}")

    for filename in os.listdir(static_dir):
        file_path = os.path.join(static_dir, filename)
        try:
            if os.path.isfile(file_path):
                shutil.copy(file_path, public_dir)
            elif os.path.isdir(file_path):
                shutil.copytree(file_path, os.path.join(public_dir, filename))
        except Exception as e:
            print(f"Failed to copy {file_path}. Exception: {e}")

def generate_page(from_path: str, template_path: str, dest_path: str, base_path: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, encoding="utf-8") as f:
        markdown = f.read()

    with open(template_path, encoding="utf-8") as f:
        template = f.read()

    html_nodes = markdown_to_html_node(markdown)
    html_text = html_nodes.to_html()
    title = extract_title(markdown)
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html_text)
    template = template.replace('href="/', 'href="'+base_path)
    template = template.replace('src="/', 'src="'+base_path)

    parent_dir = "/".join(dest_path.split("/")[:-1])
    os.makedirs(parent_dir, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, base_path: str):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    for filename in os.listdir(dir_path_content):
        source = os.path.join(dir_path_content, filename)
        target = os.path.join(dest_dir_path, filename)
        if os.path.isfile(source):
            if source.split(".")[-1] == "md":
                generate_page(source, template_path, target[:-2] + "html", base_path)
        else:
            generate_pages_recursive(source, template_path, target, base_path)

def main():
    base_path = "/"
    if len(sys.argv) > 1:
        base_path = sys.argv[1]
    copy_to_public()
    #generate_page("content/index.md", "template.html", "public/index.html")
    generate_pages_recursive("content", "template.html", "docs", base_path)

main()
