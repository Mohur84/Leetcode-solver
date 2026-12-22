class Solution:
    def waysToBuildRooms(self, prevRoom: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(prevRoom)
        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[prevRoom[i]].append(i)
        order = [0]
        for node in order:
            order.extend(children[node])
        size = [1] * n
        denominator = 1
        for node in reversed(order[1:]):
            size[prevRoom[node]] += size[node]
            denominator = denominator * size[node] % MOD
        return (
            math.factorial(n - 1)
            * pow(denominator, MOD - 2, MOD)
        ) % MOD