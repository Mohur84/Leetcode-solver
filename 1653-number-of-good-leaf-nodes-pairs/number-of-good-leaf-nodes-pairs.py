class Solution:
    def countPairs(self, root: TreeNode, distance: int) -> int:
        result = 0
        def dfs(node):
            nonlocal result
            if not node:
                return []
            if not node.left and not node.right:
                return [1]
            left = dfs(node.left)
            right = dfs(node.right)
            for a in left:
                for b in right:
                    if a + b <= distance:
                        result += 1
            return (
                [d + 1 for d in left + right if d + 1 < distance]
            )
        dfs(root)
        return result   