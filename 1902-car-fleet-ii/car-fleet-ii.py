class Solution:
    def getCollisionTimes(self, cars: List[List[int]]) -> List[float]:
        n = len(cars)
        result = [-1.0] * n
        stack = []
        for i in range(n - 1, -1, -1):
            position, speed = cars[i]
            while stack:
                j = stack[-1]
                next_position, next_speed = cars[j]
                if speed <= next_speed:
                    stack.pop()
                    continue
                collision_time = (next_position - position) / (speed - next_speed)
                if result[j] == -1 or collision_time <= result[j]:
                    result[i] = collision_time
                    break
                stack.pop()
            stack.append(i)
        return result