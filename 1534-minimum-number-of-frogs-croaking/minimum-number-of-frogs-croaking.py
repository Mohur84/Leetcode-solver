class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        counts={
            'c':0,
            'r':0,
            'o':0,
            'a':0,
            'k':0
        }
        frogs=0
        max_frogs=0
        for ch in croakOfFrogs:
            counts[ch]+=1
            if ch=='c':
                frogs+=1
                max_frogs=max(max_frogs, frogs)
            elif ch=='r':
                if counts['c']<counts['r']:
                    return -1
            elif ch=='o':
                if counts['r']<counts['o']:
                    return -1
            elif ch=='a':
                if counts['o']<counts['a']:
                    return -1
            elif ch=='k':
                if counts['a']<counts['k']:
                    return -1
                frogs-=1
        if frogs!=0:
            return -1
        if not(
            counts['c']==counts['r']==counts['o']==counts['a']==counts['k']
        ):
            return -1
        return max_frogs