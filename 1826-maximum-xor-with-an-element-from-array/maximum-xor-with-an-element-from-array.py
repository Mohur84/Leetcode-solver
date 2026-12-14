class TrieNode:
    def __init__(self):
        self.children = {}
class Solution:
    def maximizeXor(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        nums.sort()
        indexed_queries = sorted(
            [(m, x, i) for i, (x, m) in enumerate(queries)]
        )
        root = TrieNode()
        result = [-1] * len(queries)
        j = 0
        for limit, x, idx in indexed_queries:
            while j < len(nums) and nums[j] <= limit:
                node = root
                for bit in range(31, -1, -1):
                    b = (nums[j] >> bit) & 1
                    if b not in node.children:
                        node.children[b] = TrieNode()
                    node = node.children[b]
                j += 1
            if not root.children:
                continue
            node = root
            xor_value = 0
            for bit in range(31, -1, -1):
                b = (x >> bit) & 1
                opposite = 1 - b
                if opposite in node.children:
                    xor_value |= (1 << bit)
                    node = node.children[opposite]
                else:
                    node = node.children[b]
            result[idx] = xor_value
        return result