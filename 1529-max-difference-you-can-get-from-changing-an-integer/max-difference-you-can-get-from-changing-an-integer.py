class Solution:
    def maxDiff(self, num: int) -> int:
        s = str(num)
        max_str = s
        for ch in s:
            if ch != '9':
                max_str = s.replace(ch, '9')
                break
        min_str = s
        if s[0] != '1':
            min_str = s.replace(s[0], '1')
        else:
            for ch in s[1:]:
                if ch not in ('0', '1'):
                    min_str = s.replace(ch, '0')
                    break
        return int(max_str) - int(min_str)