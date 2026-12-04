class Solution:
    def numberWays(self, hats: List[List[int]]) -> int:
        MOD = 10**9 + 7
        n = len(hats)
        hat_to_people = [[] for _ in range(41)]
        for person, hat_list in enumerate(hats):
            for hat in hat_list:
                hat_to_people[hat].append(person)
        dp = [0] * (1 << n)
        dp[0] = 1
        for hat in range(1, 41):
            new_dp = dp[:]
            for mask in range(1 << n):
                if dp[mask] == 0:
                    continue
                for person in hat_to_people[hat]:
                    bit = 1 << person
                    if not mask & bit:
                        new_mask = mask | bit
                        new_dp[new_mask] = (new_dp[new_mask] + dp[mask]) % MOD
            dp = new_dp
        return dp[(1 << n) - 1]