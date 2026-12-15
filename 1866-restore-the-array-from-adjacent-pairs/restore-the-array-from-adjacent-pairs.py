class Solution:
    def restoreArray(self, adjacentPairs: list[list[int]]) -> list[int]:
        graph=defaultdict(list)
        for u, v in adjacentPairs:
            graph[u].append(v)
            graph[v].append(u)
        start=next(node for node in graph if len(graph[node])==1)
        result=[start]
        prev=None
        curr=start
        while len(result)<len(graph):
            for neighbor in graph[curr]:
                if neighbor!=prev:
                    result.append(neighbor)
                    prev, curr=curr, neighbor
                    break
        return result