from collections import deque
class Solution:
    def boxDelivering(self, boxes: List[List[int]], portsCount: int, maxBoxes: int, maxWeight: int) -> int:
        n = len(boxes)
        dp = [0] * (n + 1)
        prefix_weight = [0] * (n + 1)
        changes = [0] * (n + 1)
        for i in range(n):
            prefix_weight[i + 1] = prefix_weight[i] + boxes[i][1]
            if i > 0:
                changes[i + 1] = changes[i] + (boxes[i][0] != boxes[i - 1][0])
        q = deque([0])
        for i in range(1, n + 1):
            while q and (
                i - q[0] > maxBoxes or
                prefix_weight[i] - prefix_weight[q[0]] > maxWeight
            ):
                q.popleft()
            dp[i] = dp[q[0]] + 2 + changes[i] - changes[q[0] + 1]
            if i < n:
                value = dp[i] - changes[i + 1]
                while q and dp[q[-1]] - changes[q[-1] + 1] >= value:
                    q.pop()
                q.append(i)
        return dp[n]