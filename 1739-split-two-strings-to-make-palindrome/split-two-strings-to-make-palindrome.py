class Solution:
    def checkPalindromeFormation(self, a: str, b: str) -> bool:
        def check(x, y):
            left, right = 0, len(x) - 1
            while left < right and x[left] == y[right]:
                left += 1
                right -= 1
            return (
                is_palindrome(x, left, right) or
                is_palindrome(y, left, right)
            )
        def is_palindrome(s, left, right):
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        return check(a, b) or check(b, a)