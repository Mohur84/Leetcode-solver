from math import comb
class Solution:
    def kthSmallestPath(self, destination: List[int], k: int) -> str:
        v, h = destination
        result = []
        while v + h > 0:
            if h > 0:
                count = comb(v + h - 1, h - 1)
                if k <= count:
                    result.append('H')
                    h -= 1
                else:
                    result.append('V')
                    k -= count
                    v -= 1
            else:
                result.append('V')
                v -= 1
        return ''.join(result)