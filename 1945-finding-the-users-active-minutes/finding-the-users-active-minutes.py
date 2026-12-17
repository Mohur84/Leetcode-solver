class Solution:
    def findingUsersActiveMinutes(self, logs: List[List[int]], k: int) -> List[int]:
        from collections import defaultdict
        user_minutes = defaultdict(set)
        for user, minute in logs:
            user_minutes[user].add(minute)
        result = [0] * k
        for minutes in user_minutes.values():
            result[len(minutes) - 1] += 1
        return result