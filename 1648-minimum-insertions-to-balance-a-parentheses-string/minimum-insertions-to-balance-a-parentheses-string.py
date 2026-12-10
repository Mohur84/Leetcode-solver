class Solution:
    def minInsertions(self, s: str) -> int:
        insertions = 0
        balance = 0
        for ch in s:
            if ch == '(':
                if balance % 2 == 1:
                    insertions += 1
                    balance -= 1
                balance += 2
            else:
                balance -= 1
                if balance < 0:
                    insertions += 1
                    balance = 1
        return insertions + balance