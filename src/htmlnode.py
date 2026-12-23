class HTMLNode:
    def __init__(
        self,
        tag: str|None = None,
        value: str|None = None,
        children: list(HTMLNode)|None = None,
        props: dict(str, str)|None = None
    ) -> None:
        self.tag: str|None = tag
        self.value: str|None = value
        self.children: list(HTMLNode)|None = children
        self.props: dict(str, str)|None = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self) -> str:
        result = ""
        if self.props:
            for key, value in self.props.items():
                result += f" {key}=\"{value}\""
        return result

    def __repr__(self) -> str:
        return f"(tag: {self.tag}, value: {self.value}, children: {self.children}, props: {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag: str|None, value: str, props: dict(str, str)|None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("Empty leaf node")
        if self.tag is None:
            return self.value

        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"(tag: {self.tag}, value: {self.value}, props: {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list[HTMLNode], props: dict(str, str)|None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("Parent node with no tag")
        if self.children is None:
            raise ValueError("Parent node with no children")

        result: str = ""
        for child in self.children:
            if not isinstance(child, str):
                result += child.to_html()
            else:
                print(child)
        return f"<{self.tag}>{result}</{self.tag}>"
