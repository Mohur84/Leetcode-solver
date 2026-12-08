from collections import deque
class FenwickTree:
    def __init__(self, n):
        self.tree = [0] * (n + 1)
    def update(self, i, delta):
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & -i
    def query(self, i):
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & -i
        return total
class Solution:
    def minInteger(self, num: str, k: int) -> str:
        positions = [deque() for _ in range(10)]
        for i, digit in enumerate(num, 1):
            positions[int(digit)].append(i)
        n = len(num)
        bit = FenwickTree(n)
        for i in range(1, n + 1):
            bit.update(i, 1)
        result = []
        for _ in range(n):
            for digit in range(10):
                if not positions[digit]:
                    continue
                pos = positions[digit][0]
                cost = bit.query(pos) - 1
                if cost <= k:
                    k -= cost
                    result.append(str(digit))
                    positions[digit].popleft()
                    bit.update(pos, -1)
                    break
        return ''.join(result)