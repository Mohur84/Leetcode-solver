class Solution:
    def checkIfPrerequisite(self, n: int, prerequisites: list[list[int]], queries: list[list[int]]) -> list[bool]:
        adj = [[] for _ in range(n)]
        for v,u in prerequisites:
            adj[v].append(u)
        def dfs(node,vis):
            vis[node] = True 
            for neigh in adj[node]:
                if not vis[neigh]:
                    dfs(neigh,vis)
        ans = []
        for u,v in queries:
            vis = [False]*(n)
            dfs(u,vis)
            if vis[v]:
                ans.append(True)
            else:
                ans.append(False)    
        return ans        