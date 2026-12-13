class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        MOD = 10**9 + 7
        size = max(instructions)
        bit = [0] * (size + 1)
        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total
        def update(i):
            while i <= size:
                bit[i] += 1
                i += i & -i
        cost = 0
        for i, num in enumerate(instructions):
            less = query(num - 1)
            greater = i - query(num)
            cost += min(less, greater)
            cost %= MOD
            update(num)
        return cost