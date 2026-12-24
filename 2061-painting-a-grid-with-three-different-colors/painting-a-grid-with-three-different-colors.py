class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        MOD = 10**9 + 7
        states = []
        def generate(row, current):
            if row == m:
                states.append(tuple(current))
                return
            for color in range(3):
                if row == 0 or current[-1] != color:
                    current.append(color)
                    generate(row + 1, current)
                    current.pop()
        generate(0, [])
        k = len(states)
        graph = [[] for _ in range(k)]
        for i in range(k):
            for j in range(k):
                if all(states[i][r] != states[j][r] for r in range(m)):
                    graph[i].append(j)
        dp = [1] * k
        for _ in range(1, n):
            ndp = [0] * k
            for i in range(k):
                for j in graph[i]:
                    ndp[j] = (ndp[j] + dp[i]) % MOD
            dp = ndp
        return sum(dp) % MOD