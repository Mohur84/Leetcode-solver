class Solution:
    def maximumRemovals(self, s: str, p: str, removable: List[int]) -> int:
        def is_subsequence(k):
            removed = set(removable[:k])
            j = 0
            for i, ch in enumerate(s):
                if i in removed:
                    continue
                if j < len(p) and ch == p[j]:
                    j += 1
                if j == len(p):
                    return True
            return j == len(p)
        left, right = 0, len(removable)
        while left < right:
            mid = (left + right + 1) // 2
            if is_subsequence(mid):
                left = mid
            else:
                right = mid - 1
        return left