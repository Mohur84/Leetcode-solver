class Solution:
    def longestBeautifulSubstring(self, word: str) -> int:
        vowels = "aeiou"
        count = 1
        unique = 1
        ans = 0
        for i in range(1, len(word)):
            if word[i] < word[i - 1]:
                count = 1
                unique = 1
            else:
                count += 1
                if word[i] != word[i - 1]:
                    unique += 1
            if unique == 5:
                ans = max(ans, count)
        return ans