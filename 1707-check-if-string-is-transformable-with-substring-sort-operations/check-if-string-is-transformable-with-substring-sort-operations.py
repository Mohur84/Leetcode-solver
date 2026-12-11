from collections import deque
class Solution:
    def isTransformable(self, s: str, t: str) -> bool:
        positions = [deque() for _ in range(10)]
        for i, ch in enumerate(s):
            positions[int(ch)].append(i)
        for ch in t:
            digit = int(ch)
            if not positions[digit]:
                return False
            idx = positions[digit][0]
            for smaller in range(digit):
                if positions[smaller] and positions[smaller][0] < idx:
                    return False
            positions[digit].popleft()
        return True