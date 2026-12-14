class Solution:
    def minMoves(self, nums: List[int], k: int) -> int:
        positions = [i for i, num in enumerate(nums) if num == 1]
        adjusted = [positions[i] - i for i in range(len(positions))]
        prefix = [0]
        for x in adjusted:
            prefix.append(prefix[-1] + x)
        ans = float('inf')
        for i in range(len(adjusted) - k + 1):
            mid = i + k // 2
            median = adjusted[mid]
            left_sum = median * (mid - i) - (prefix[mid] - prefix[i])
            right_sum = (prefix[i + k] - prefix[mid + 1]) - median * (i + k - mid - 1)
            ans = min(ans, left_sum + right_sum)
        return ans