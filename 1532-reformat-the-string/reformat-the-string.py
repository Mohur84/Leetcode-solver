class Solution:
    def reformat(self, s: str) -> str:
        letters = []
        digits = []
        for ch in s:
            if ch.isdigit():
                digits.append(ch)
            else:
                letters.append(ch)
        if abs(len(letters) - len(digits)) > 1:
            return ""
        if len(letters) > len(digits):
            letters, digits = digits, letters
        result = []
        for i in range(len(letters)):
            result.append(digits[i])
            result.append(letters[i])
        if len(digits) > len(letters):
            result.append(digits[-1])
        return "".join(result)