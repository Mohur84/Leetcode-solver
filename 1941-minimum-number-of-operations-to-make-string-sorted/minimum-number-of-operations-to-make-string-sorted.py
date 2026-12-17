class Solution:
    def makeStringSorted(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        fact = [1] * (n + 1)
        inv_fact = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD
        inv_fact[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n, 0, -1):
            inv_fact[i - 1] = inv_fact[i] * i % MOD
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        denominator = 1
        for count in freq:
            denominator = denominator * inv_fact[count] % MOD
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            remaining = n - i
            smaller = sum(freq[:idx])
            ways = fact[remaining - 1] * denominator % MOD
            ans = (ans + smaller * ways) % MOD
            denominator = denominator * fact[freq[idx]] % MOD
            freq[idx] -= 1
            denominator = denominator * inv_fact[freq[idx]] % MOD
        return ans