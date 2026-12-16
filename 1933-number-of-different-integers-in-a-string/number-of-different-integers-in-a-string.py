class Solution:
    def numDifferentIntegers(self, word: str) -> int:
        import re
        return len({str(int(x)) for x in re.findall(r'\d+', word)})