class Solution:
    def minOperationsToFlip(self, expression: str) -> int:
        nums = []
        ops = []
        def merge(a, b, op):
            v1, c1 = a
            v2, c2 = b
            if op == '&':
                val = v1 & v2
                if v1 == 1 and v2 == 1:
                    cost = min(c1, c2)
                elif v1 == 0 and v2 == 0:
                    cost = min(c1 + c2, 1 + min(c1, c2))
                else:
                    cost = min(c1 if v1 == 0 else c2, 1)
            else:
                val = v1 | v2
                if v1 == 0 and v2 == 0:
                    cost = min(c1, c2)
                elif v1 == 1 and v2 == 1:
                    cost = min(c1 + c2, 1 + min(c1, c2))
                else:
                    cost = min(c1 if v1 == 1 else c2, 1)
            return (val, cost)
        def apply():
            b = nums.pop()
            a = nums.pop()
            op = ops.pop()
            nums.append(merge(a, b, op))
        for ch in expression:
            if ch in '01':
                nums.append((int(ch), 1))
            elif ch == '(':
                ops.append(ch)
            elif ch == ')':
                while ops and ops[-1] != '(':
                    apply()
                ops.pop()
            else:
                while ops and ops[-1] != '(':
                    apply()
                ops.append(ch)
        while ops:
            apply()
        return nums[0][1]