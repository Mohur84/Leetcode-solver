class Solution:
    def canConvertString(self, s: str, t: str, k: int) -> bool:
        if len(s) != len(t):
            return False
        used = [0] * 26
        for a, b in zip(s, t):
            shift = (ord(b) - ord(a)) % 26
            if shift == 0:
                continue
            move = shift + 26 * used[shift]
            if move > k:
                return False
            used[shift] += 1
        return True