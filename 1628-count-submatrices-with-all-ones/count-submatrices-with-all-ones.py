class Solution:
    def numSubmat(self, mat: list[list[int]]) -> int:
        m, n=len(mat), len(mat[0])
        heights=[0]*n
        result=0
        for row in mat:
            for j in range(n):
                heights[j]=heights[j]+1 if row[j]==1 else 0
            stack=[]
            dp=[0]*n
            for j in range(n):
                while stack and heights[stack[-1]]>=heights[j]:
                    stack.pop()
                if stack:
                    prev=stack[-1]
                    dp[j]=dp[prev]+heights[j]*(j-prev)
                else:
                    dp[j]=heights[j]*(j+1)
                stack.append(j)
                result+=dp[j]
        return result