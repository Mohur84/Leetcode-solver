class Solution:
    def maximumNumber(self, num: str, change: List[int]) -> str:
        result = list(num)
        started = False
        for i in range(len(result)):
            digit = int(result[i])
            if change[digit] >= digit and started:
                result[i] = str(change[digit])
            elif change[digit] > digit and not started:
                result[i] = str(change[digit])
                started = True
            elif started:
                break
        return ''.join(result)