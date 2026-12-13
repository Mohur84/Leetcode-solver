from collections import deque
class Solution:
    def findLexSmallestString(self, s: str, a: int, b: int) -> str:
        seen = {s}
        queue = deque([s])
        result = s
        while queue:
            curr = queue.popleft()
            result = min(result, curr)
            added = ''.join(
                str((int(ch) + a) % 10) if i % 2 == 1 else ch
                for i, ch in enumerate(curr)
            )
            rotated = curr[-b:] + curr[:-b]
            for nxt in (added, rotated):
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return result