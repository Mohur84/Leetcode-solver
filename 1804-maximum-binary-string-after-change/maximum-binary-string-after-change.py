class Solution:
    def maximumBinaryString(self, binary: str) -> str:
        n = len(binary)
        first_zero = binary.find('0')
        if first_zero == -1:
            return binary
        zeros = binary.count('0')
        ones = n - zeros
        pos = first_zero + zeros - 1
        return '1' * pos + '0' + '1' * (n - pos - 1)