class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        years = [0] * 101
        for birth, death in logs:
            years[birth - 1950] += 1
            years[death - 1950] -= 1
        population = 0
        max_population = 0
        answer = 1950
        for i, change in enumerate(years):
            population += change
            if population > max_population:
                max_population = population
                answer = 1950 + i
        return answer