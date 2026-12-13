class Solution:
    def maxProfit(self, inventory: List[int], orders: int) -> int:
        MOD = 10**9 + 7
        inventory.sort(reverse=True)
        inventory.append(0)
        profit = 0
        colors = 1
        for i in range(len(inventory) - 1):
            if inventory[i] > inventory[i + 1]:
                count = (inventory[i] - inventory[i + 1]) * colors

                if orders >= count:
                    profit += colors * (
                        inventory[i] * (inventory[i] + 1)
                        - inventory[i + 1] * (inventory[i + 1] + 1)
                    ) // 2
                    orders -= count
                else:
                    full, remainder = divmod(orders, colors)
                    profit += colors * (
                        inventory[i] * (inventory[i] + 1)
                        - (inventory[i] - full) * (inventory[i] - full + 1)
                    ) // 2
                    profit += remainder * (inventory[i] - full)
                    return profit % MOD
            colors += 1
        return profit % MOD