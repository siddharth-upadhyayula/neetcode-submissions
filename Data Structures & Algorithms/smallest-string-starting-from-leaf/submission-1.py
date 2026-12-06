# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

sys.setrecursionlimit(20000)

class Solution:
    def smallestFromLeaf(self, root: Optional[TreeNode]) -> str:
        res = None
        
        def dfs(node, path):
            nonlocal res
            if not node:
                return

            path = chr(node.val + ord('a')) + path

            if not node.left and not node.right:
                if res is None or path < res:
                    res = path

            dfs(node.left, path)
            dfs(node.right, path)

            return res

        return dfs(root, "")
