class Solution:
    def maxValue(self, n: str, x: int) -> str:
        digit=str(x)
        if n[0]=='-':
            for i in range(1, len(n)):
                if int(n[i])>x:
                    return n[:i]+digit+n[i:]
            return n+digit
        for i in range(len(n)):
            if int(n[i])<x:
                return n[:i]+digit+n[i:]
        return n+digit