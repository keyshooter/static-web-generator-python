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
        if delimiter not in old_node.text:
            raise Exception("invalid markdown syntax")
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


