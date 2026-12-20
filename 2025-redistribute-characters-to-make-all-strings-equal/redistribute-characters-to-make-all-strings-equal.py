class Solution:
    def makeEqual(self, words: list[str]) -> bool:
        from collections import Counter
        count=Counter(''.join(words))
        return all(v%len(words)==0 for v in count.values())