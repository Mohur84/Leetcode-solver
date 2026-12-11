from collections import Counter
class Solution:
    def numTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        def count(nums_a, nums_b):
            freq = Counter(nums_b)
            result = 0
            for x in nums_a:
                target = x * x
                for y, cnt in freq.items():
                    if target % y == 0:
                        z = target // y
                        if z in freq:
                            if y == z:
                                result += cnt * (cnt - 1) // 2
                            elif y < z:
                                result += cnt * freq[z]
            return result
        return count(nums1, nums2) + count(nums2, nums1)