class Solution:
    def checkArithmeticSubarrays(self, nums: List[int], l: List[int], r: List[int]) -> List[bool]:
        result = []
        for left, right in zip(l, r):
            arr = sorted(nums[left:right + 1])
            diff = arr[1] - arr[0]
            is_arithmetic = all(
                arr[i] - arr[i - 1] == diff
                for i in range(2, len(arr))
            )
            result.append(is_arithmetic)
        return result