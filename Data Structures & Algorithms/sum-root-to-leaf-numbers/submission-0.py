class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        res = 0

        def dfs(node, path):
            if not node:
                return

            nonlocal res
            path += str(node.val)

            if not node.left and not node.right:
                res += int(path)
                return

            dfs(node.left, path)
            dfs(node.right, path)

        dfs(root, "")
        return res