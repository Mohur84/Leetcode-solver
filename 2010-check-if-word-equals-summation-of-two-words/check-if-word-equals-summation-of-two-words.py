class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        def value(word):
            return int(''.join(str(ord(ch)-ord('a')) for ch in word))
        return value(firstWord)+value(secondWord)==value(targetWord)