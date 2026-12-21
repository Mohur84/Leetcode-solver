class Solution:
    def minDifference(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        prefix = [[0] * 101 for _ in range(n + 1)]
        for i, num in enumerate(nums):
            prefix[i + 1] = prefix[i].copy()
            prefix[i + 1][num] += 1
        ans = []
        for left, right in queries:
            previous = -1
            best = float('inf')
            for num in range(1, 101):
                if prefix[right + 1][num] - prefix[left][num] > 0:
                    if previous != -1:
                        best = min(best, num - previous)
                    previous = num
            ans.append(best if best != float('inf') else -1)
        return ans