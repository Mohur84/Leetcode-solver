class Solution:
    def mostCompetitive(self, nums: List[int], k: int) -> List[int]:
        stack = []
        remove = len(nums) - k
        for num in nums:
            while stack and remove > 0 and stack[-1] > num:
                stack.pop()
                remove -= 1
            stack.append(num)
        return stack[:k]