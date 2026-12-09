class Solution:
    def minNumberOperations(self, target: List[int]) -> int:
        result = target[0]
        for i in range(1, len(target)):
            result += max(0, target[i] - target[i - 1])
        return result