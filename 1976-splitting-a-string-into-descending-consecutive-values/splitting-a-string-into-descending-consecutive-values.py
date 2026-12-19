class Solution:
    def splitString(self, s: str) -> bool:
        n = len(s)
        def dfs(index, previous, count):
            if index == n:
                return count >= 2
            num = 0
            for i in range(index, n):
                num = num * 10 + int(s[i])
                if count == 0:
                    if dfs(i + 1, num, count + 1):
                        return True
                elif num == previous - 1:
                    if dfs(i + 1, num, count + 1):
                        return True
                elif num >= previous:
                    break
            return False
        return dfs(0, 0, 0)