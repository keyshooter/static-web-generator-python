import re
from enum import Enum

from htmlnode import (
    LeafNode,
    ParentNode,
)
from textnode import (
    TextNode,
    TextType,
    text_node_to_html_node,
)
from textnode_operations import (
    text_to_textnodes,
)


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    lines = markdown.split("\n\n")
    useful_lines = [line.strip() for line in lines if line.strip() != ""]
    return useful_lines


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE

    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    
    if block.startswith("1. "):
        for i, line in enumerate(lines, 1):
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def generate_blockquote(text: str) -> LeafNode:
    lines = text.split("\n")
    paragraph = "\n".join([line.strip(">").strip() for line in lines])

    blockquote = LeafNode("blockquote", paragraph)

    return blockquote


def generate_list_elements(lines: list[str]) -> list[ParentNode]:
    elements: list[ParentNode] = []
    for line in lines:
        _, text = line.split(" ", 1)
        if text == "":
            continue
        text_nodes = text_to_textnodes(text)
        list_element = ParentNode("li", [])
        for text_node in text_nodes:
            list_element.children.append(text_node_to_html_node(text_node))
        elements.append(
            list_element    
        )
    return elements


def geneterate_list_nodes(text: str, list_tag: str = "ul") -> ParentNode:
    lines = text.split("\n")
    elements = generate_list_elements(lines)
    list_parent = ParentNode(list_tag, elements)
    return list_parent


def generate_paragraph(text: str) -> ParentNode:
    parsed_text = text.replace("\n", " ")

    text_nodes = text_to_textnodes(parsed_text)

    paragraph = ParentNode("p", [])

    for text_node in text_nodes:
        paragraph.children.append(text_node_to_html_node(text_node))
    return paragraph


def generate_codeblock(text: str) -> ParentNode:
    text_node = TextNode(text.lstrip("```\n").strip("```"), TextType.CODE)

    return ParentNode("pre", [text_node_to_html_node(text_node)])


def generate_headings(text: str) -> LeafNode:
    if not text.startswith("#"):
        raise Exception("Text is not title")
    heading_type, title_text = text.split(" ", 1)
    if len(heading_type) > 6:
        heading_type = heading_type[:6]

    return LeafNode(f"h{len(heading_type)}", title_text)
    

def markdown_to_html_node(markdown: str) -> HTMLNode:
    container = ParentNode("div", [])

    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        leaf: LeafNode|ParentNode = None
        match block_to_block_type(block):
            case BlockType.HEADING:
                leaf = generate_headings(block)
            case BlockType.CODE:
                leaf = generate_codeblock(block)
            case BlockType.QUOTE:
                leaf = generate_blockquote(block)
            case BlockType.UNORDERED_LIST:
                leaf = geneterate_list_nodes(block)
            case BlockType.ORDERED_LIST:
                leaf = geneterate_list_nodes(block, "ol")
            case BlockType.PARAGRAPH:
                leaf = generate_paragraph(block)
            case _:
                raise RuntimeError("unable to determinate the block type")
        container.children.append(leaf)

    return container


def extract_title(markdown: str) -> str:
    result = ""
    blocks = markdown_to_blocks(markdown)
    
    for block in blocks:
        lines = block.split("\n")
        for line in lines:
            if line.startswith("# "):
                return line.strip("# ")
    raise Exception("Title not found")
