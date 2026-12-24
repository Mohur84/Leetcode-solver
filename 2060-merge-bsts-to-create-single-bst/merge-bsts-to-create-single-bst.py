class Solution:
    def canMerge(self, trees: List[TreeNode]) -> Optional[TreeNode]:
        roots = {tree.val: tree for tree in trees}
        leaves = set()
        for tree in trees:
            if tree.left:
                leaves.add(tree.left.val)
            if tree.right:
                leaves.add(tree.right.val)
        candidates = [tree for tree in trees if tree.val not in leaves]
        if len(candidates) != 1:
            return None
        root = candidates[0]
        del roots[root.val]
        def dfs(node, low, high):
            if not node:
                return True
            if not low < node.val < high:
                return False
            if node.left is None and node.right is None and node.val in roots:
                subtree = roots.pop(node.val)
                node.left = subtree.left
                node.right = subtree.right
            return (
                dfs(node.left, low, node.val)
                and dfs(node.right, node.val, high)
            )
        if not dfs(root, float('-inf'), float('inf')) or roots:
            return None
        return root