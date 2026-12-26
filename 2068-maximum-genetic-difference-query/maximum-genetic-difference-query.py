class TrieNode:
    def __init__(self):
        self.children = [None, None]
        self.count = 0


class Solution:
    def maxGeneticDifference(self, parents: List[int], queries: List[List[int]]) -> List[int]:
        n = len(parents)
        children = [[] for _ in range(n)]
        root = -1
        for node, parent in enumerate(parents):
            if parent == -1:
                root = node
            else:
                children[parent].append(node)
        queries_at = [[] for _ in range(n)]
        for idx, (node, value) in enumerate(queries):
            queries_at[node].append((value, idx))
        root_trie = TrieNode()
        ans = [0] * len(queries)
        def insert(value, delta):
            node = root_trie
            node.count += delta
            for bit in range(17, -1, -1):
                b = (value >> bit) & 1
                if node.children[b] is None:
                    node.children[b] = TrieNode()
                node = node.children[b]
                node.count += delta
        def maximum_xor(value):
            node = root_trie
            result = 0
            for bit in range(17, -1, -1):
                b = (value >> bit) & 1
                opposite = 1 - b
                if node.children[opposite] and node.children[opposite].count > 0:
                    result |= 1 << bit
                    node = node.children[opposite]
                else:
                    node = node.children[b]
            return result
        def dfs(start):
            stack = [(start, 0, False)]
            while stack:
                node, child_idx, exiting = stack.pop()
                if not exiting:
                    insert(node, 1)
                    for value, idx in queries_at[node]:
                        ans[idx] = maximum_xor(value)
                    stack.append((node, 0, True))
                    for child in reversed(children[node]):
                        stack.append((child, 0, False))
                else:
                    insert(node, -1)
        dfs(root)
        return ans