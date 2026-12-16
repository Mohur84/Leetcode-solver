class Solution:
    def countPairs(self, nums: List[int], low: int, high: int) -> int:
        class TrieNode:
            def __init__(self):
                self.children = [None, None]
                self.count = 0
        def count_less_than(x, limit):
            node = root
            result = 0
            for bit in range(15, -1, -1):
                if node is None:
                    break
                b = (x >> bit) & 1
                k = (limit >> bit) & 1
                if k == 1:
                    if node.children[b] is not None:
                        result += node.children[b].count
                    node = node.children[1 - b]
                else:
                    node = node.children[b]
            return result
        def insert(x):
            node = root
            node.count += 1
            for bit in range(15, -1, -1):
                b = (x >> bit) & 1
                if node.children[b] is None:
                    node.children[b] = TrieNode()
                node = node.children[b]
                node.count += 1
        root = TrieNode()
        ans = 0
        for num in nums:
            ans += count_less_than(num, high + 1)
            ans -= count_less_than(num, low)
            insert(num)
        return ans