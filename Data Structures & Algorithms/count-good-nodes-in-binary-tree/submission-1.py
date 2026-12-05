class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, prev):
            if not node:
                return 0

            count = 1 if node.val >= prev else 0

            prev = max(prev, node.val)

            count += dfs(node.left, prev)
            count += dfs(node.right, prev)

            return count

        return dfs(root, root.val)
