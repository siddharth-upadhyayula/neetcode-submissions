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
        level = 0
        res = []
        queue = deque([(root, 0)])
        answer = 0
        while queue:
            levelsize = len(queue)
            levels = []
            first = queue[0][1]
            last = queue[-1][1]
            answer = max(answer, last-first+1)

            for r in range(levelsize):
                current, index = queue.popleft()
                index-=first
                if current.left:
                    queue.append((current.left, 2*index))
                if current.right:
                    queue.append((current.right, 2*index+1))
                levels.append(current.val)
                
            res.append(levels)
        return answer