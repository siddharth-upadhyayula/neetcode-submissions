# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        queue = deque([(root, 0)])
        res = 0

        while queue:
            levelsize = len(queue)
            res = max(res, queue[-1][1] - queue[0][1] + 1)

            for r in range(levelsize):
                current, idx = queue.popleft()
                if current.left:
                    queue.append((current.left, 2 * idx))
                if current.right:
                    queue.append((current.right, 2 * idx + 1))

        return res