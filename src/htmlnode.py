class HTMLNode:
    tag: str | None
    value: str | None
    children: list["HTMLNode"] | None
    props: dict[str, str] | None

    def __init__(
        self,
        tag: str = None,
        value: any = None,
        children: list["HTMLNode"] = None,
        props: dict[str, str] = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError("children must implement behaviour")

    def props_to_html(self):
        if self.props is None:
            return ""
        if len(self.props.items()) == 0:
            return ""
        return " " + " ".join([f'{prop[0]}="{prop[1]}"' for prop in self.props.items()])
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict[str, str] | None = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("node missing value")
        if self.tag is None:
            return self.value
        return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[LeafNode], props: dict[str, str] | None = None):
        super().__init__(tag, children=children, props=props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("node missing tag")
        if self.children is None:
            raise ValueError("node has no children")
        open_tag, close_tag = f"<{self.tag}{self.props_to_html()}>", f"</{self.tag}>"
        final_render = ""
        for child in self.children:
            final_render += child.to_html()
        return f"{open_tag}{final_render}{close_tag}"

    def __repr__(self):
        return f"ParentNode({self.tag}, {self.children}, {self.props})"
