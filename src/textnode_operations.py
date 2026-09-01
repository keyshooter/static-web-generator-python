import re

from textnode import (
    TextNode,
    TextType,
)


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []

    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            result.append(old_node)
            continue
        text_chunks = old_node.text.split(delimiter)
        if len(text_chunks) % 2 == 0:
            raise Exception("invalid markdown, formatted section not closed")
        for i, text in enumerate(text_chunks):
            if text == "":
                continue
            if i % 2 == 0:
                result.append(TextNode(text, TextType.TEXT))
            else:
                result.append(TextNode(text, text_type))
        
    return result


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []

    for old_node in old_nodes:
        if old_node.text == "":
            continue
        if old_node.text_type != TextType.TEXT:
            result.append(old_node)
            continue
        images = extract_markdown_images(old_node.text)
        if len(images) == 0:
            result.append(old_node)
            continue
        choped_text = old_node.text
        for image in images:
            sections = choped_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section is not closed")
            if sections[0] != "":
                result.append(TextNode(sections[0], TextType.TEXT))
            result.append(TextNode(image[0], TextType.IMAGE, image[1]))
            choped_text = sections[1]
        if choped_text != "":
            result.append(TextNode(choped_text, TextType.TEXT)) 
    return result


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []

    for old_node in old_nodes:
        if old_node.text == "":
            continue
        if old_node.text_type != TextType.TEXT:
            result.append(old_node)
            continue
        links = extract_markdown_links(old_node.text)
        if len(links) == 0:
            result.append(old_node)
            continue
        choped_text = old_node.text
        for link in links:
            sections = choped_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, link section is not closed")
            if sections[0] != "":
                result.append(TextNode(sections[0], TextType.TEXT))
            result.append(TextNode(link[0], TextType.LINK, link[1]))
            choped_text = sections[1]
        if choped_text != "":
            result.append(TextNode(choped_text, TextType.TEXT)) 
    return result


def text_to_textnodes(text: str) -> list[TextNode]:
    text_node = TextNode(text, TextType.TEXT)
    return split_nodes_delimiter(split_nodes_delimiter(split_nodes_delimiter(split_nodes_image(split_nodes_link([text_node])), "**", TextType.BOLD), "_", TextType.ITALIC), "`", TextType.CODE)


def markdown_to_blocks(markdown: str) -> list[str]:
    lines = markdown.split("\n\n")
    useful_lines = [line.strip() for line in lines if line.strip() != ""]
    return useful_lines
