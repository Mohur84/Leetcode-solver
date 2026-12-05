class Solution:
    def countTriplets(self, arr: List[int]) -> int:
        count = 0
        prefix = [0]
        for num in arr:
            prefix.append(prefix[-1] ^ num)
        n = len(arr)
        for i in range(n):
            for k in range(i + 1, n):
                if prefix[i] == prefix[k + 1]:
                    count += k - i
        return count