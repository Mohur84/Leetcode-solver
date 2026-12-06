class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        required = 1 << k
        if len(s) - k + 1 < required:
            return False
        seen = set()
        for i in range(len(s) - k + 1):
            seen.add(s[i:i + k])
            if len(seen) == required:
                return True
        return False