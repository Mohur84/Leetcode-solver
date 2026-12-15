class Solution:
    def closestCost(self, baseCosts: List[int], toppingCosts: List[int], target: int) -> int:
        possible = {0}
        for cost in toppingCosts:
            current = list(possible)
            for total in current:
                possible.add(total + cost)
                possible.add(total + 2 * cost)
        ans = baseCosts[0]
        for base in baseCosts:
            for topping in possible:
                total = base + topping
                if (abs(total - target) < abs(ans - target) or
                    (abs(total - target) == abs(ans - target) and total < ans)):
                    ans = total
        return ans