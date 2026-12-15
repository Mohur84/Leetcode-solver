class Solution:
    def minOperations(self, nums1: List[int], nums2: List[int]) -> int:
        if len(nums1) > 6 * len(nums2) or len(nums2) > 6 * len(nums1):
            return -1
        sum1 = sum(nums1)
        sum2 = sum(nums2)
        if sum1 == sum2:
            return 0
        if sum1 > sum2:
            nums1, nums2 = nums2, nums1
        diff = sum(nums2) - sum(nums1)
        changes = [0] * 6
        for num in nums1:
            changes[6 - num] += 1
        for num in nums2:
            changes[num - 1] += 1
        operations = 0
        for gain in range(5, 0, -1):
            count = changes[gain]
            take = min(count, (diff + gain - 1) // gain)
            operations += take
            diff -= take * gain
            if diff <= 0:
                return operations
        return -1