class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        destinations = {path[1] for path in paths}
        origins = {path[0] for path in paths}
        return (destinations - origins).pop()