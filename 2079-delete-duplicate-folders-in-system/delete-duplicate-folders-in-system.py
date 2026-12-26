class Solution:
    def deleteDuplicateFolder(self, paths: List[List[str]]) -> List[List[str]]:
        from collections import defaultdict
        class Node:
            def __init__(self):
                self.children = {}
                self.deleted = False
        root = Node()
        for path in paths:
            node = root
            for name in path:
                if name not in node.children:
                    node.children[name] = Node()
                node = node.children[name]
        signatures = defaultdict(list)
        def serialize(node):
            if not node.children:
                return ""
            parts = []
            for name in sorted(node.children):
                parts.append(name + "(" + serialize(node.children[name]) + ")")
            signature = "".join(parts)
            signatures[signature].append(node)
            return signature
        serialize(root)
        for nodes in signatures.values():
            if len(nodes) > 1:
                for node in nodes:
                    node.deleted = True
        result = []
        def collect(node, path):
            for name, child in node.children.items():
                if child.deleted:
                    continue
                new_path = path + [name]
                result.append(new_path)
                collect(child, new_path)
        collect(root, [])
        return result