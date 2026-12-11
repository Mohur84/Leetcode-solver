class Solution:
    def maximumRequests(self, n: int, requests: List[List[int]]) -> int:
        m = len(requests)
        ans = 0
        for mask in range(1 << m):
            if mask.bit_count() <= ans:
                continue
            balance = [0] * n
            for i in range(m):
                if mask & (1 << i):
                    frm, to = requests[i]
                    balance[frm] -= 1
                    balance[to] += 1
            if all(x == 0 for x in balance):
                ans = mask.bit_count()
        return ans