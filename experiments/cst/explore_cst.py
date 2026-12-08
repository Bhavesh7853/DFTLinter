
"""Explore a Verible CST using Python and anytree."""

import json
from pathlib import Path

from anytree import Node, RenderTree, PreOrderIter


BASE_DIR = Path(__file__).resolve().parent
JSON_FILE = BASE_DIR / "sample.json"
SOURCE_FILE = BASE_DIR / "sample.sv"


def build_tree(data, parent=None):
    """Recursively convert JSON nodes into anytree nodes."""

    if data is None:
        return None

    node = Node(
        data["tag"],
        parent=parent,
        tag=data["tag"],
        text=data.get("text"),
        start=data.get("start"),
        end=data.get("end"),
    )

    for child in data.get("children", []):
        build_tree(child, parent=node)

    return node


def main():
    with JSON_FILE.open(encoding="utf-8") as file:
        data = json.load(file)

    source = SOURCE_FILE.read_bytes()

    file_key = "experiments/cst/sample.sv"
    root = build_tree(data[file_key]["tree"])

    print("Root node:", root.tag)
    print("Total nodes:", sum(1 for _ in PreOrderIter(root)))

    print("\n=== SYNTAX TREE ===")

    for prefix, _, node in RenderTree(root):
        print(f"{prefix}{node.tag}")

    print("\n=== IMPORTANT HARDWARE CONSTRUCTS ===")

    important_tags = {
        "kModuleDeclaration",
        "kPortDeclaration",
        "kAlwaysStatement",
        "kEventExpression",
        "kNonblockingAssignmentStatement",
    }

    for node in PreOrderIter(root):
        if node.tag in important_tags:
            print(node.tag)

    print("\n=== CLOCK EDGE TOKENS ===")

    for node in PreOrderIter(root):
        if node.tag in {"posedge", "negedge"}:
            token = source[node.start:node.end].decode("utf-8")
            line = source.count(b"\n", 0, node.start) + 1

            print(f"Edge: {token}, Line: {line}")


if __name__ == "__main__":
    main()
