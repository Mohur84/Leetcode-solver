from math import gcd
class Solution:
    def countDifferentSubsequenceGCDs(self, nums: List[int]) -> int:
        present = set(nums)
        max_num = max(nums)
        ans = 0
        for x in range(1, max_num + 1):
            current_gcd = 0
            for multiple in range(x, max_num + 1, x):
                if multiple in present:
                    current_gcd = gcd(current_gcd, multiple)
                if current_gcd == x:
                    ans += 1
                    break
        return ans