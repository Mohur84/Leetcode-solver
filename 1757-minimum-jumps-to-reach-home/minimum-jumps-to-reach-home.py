from collections import deque
class Solution:
    def minimumJumps(self, forbidden: List[int], a: int, b: int, x: int) -> int:
        forbidden = set(forbidden)
        limit = max(max(forbidden, default=0) + a + b + x, 6000)
        queue = deque([(0, 0, False)])
        visited = {(0, False)}
        while queue:
            pos, jumps, last_backward = queue.popleft()
            if pos == x:
                return jumps
            forward = pos + a
            if forward <= limit and forward not in forbidden and (forward, False) not in visited:
                visited.add((forward, False))
                queue.append((forward, jumps + 1, False))
            backward = pos - b
            if not last_backward and backward >= 0 and backward not in forbidden and (backward, True) not in visited:
                visited.add((backward, True))
                queue.append((backward, jumps + 1, True))
        return -1