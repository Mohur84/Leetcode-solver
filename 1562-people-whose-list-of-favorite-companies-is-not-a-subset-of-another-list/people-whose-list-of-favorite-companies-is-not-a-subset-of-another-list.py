class Solution:
    def peopleIndexes(self, favoriteCompanies: List[List[str]]) -> List[int]:
        sets = [set(companies) for companies in favoriteCompanies]
        result = []
        for i, companies in enumerate(sets):
            if not any(
                i != j and companies.issubset(other)
                for j, other in enumerate(sets)
            ):
                result.append(i)
        return result