class Solution:
    def longestCommonSubpath(self, n: int, paths: List[List[int]]) -> int:
        MOD1 = 10**9 + 7
        MOD2 = 10**9 + 9
        BASE = 100003
        paths.sort(key=len)
        m = len(paths[0])
        powers1 = [1] * (m + 1)
        powers2 = [1] * (m + 1)
        for i in range(1, m + 1):
            powers1[i] = powers1[i - 1] * BASE % MOD1
            powers2[i] = powers2[i - 1] * BASE % MOD2
        prefixes = []
        for path in paths:
            p1 = [0]
            p2 = [0]
            for x in path:
                p1.append((p1[-1] * BASE + x + 1) % MOD1)
                p2.append((p2[-1] * BASE + x + 1) % MOD2)
            prefixes.append((p1, p2))
        def check(length):
            if length == 0:
                return True
            p1, p2 = prefixes[0]
            common = set()
            for i in range(m - length + 1):
                h1 = (p1[i + length] - p1[i] * powers1[length]) % MOD1
                h2 = (p2[i + length] - p2[i] * powers2[length]) % MOD2
                common.add((h1, h2))
            for p1, p2 in prefixes[1:]:
                current = set()
                for i in range(len(p1) - length):
                    h1 = (p1[i + length] - p1[i] * powers1[length]) % MOD1
                    h2 = (p2[i + length] - p2[i] * powers2[length]) % MOD2
                    key = (h1, h2)
                    if key in common:
                        current.add(key)
                common = current
                if not common:
                    return False
            return bool(common)
        left, right = 0, m
        while left < right:
            mid = (left + right + 1) // 2
            if check(mid):
                left = mid
            else:
                right = mid - 1
        return left