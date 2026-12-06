class Solution:
    def lowestCommonAncestor(self, root, p, q):

        # No target exists in an empty subtree
        if not root:
            return None

        # A node can be an ancestor of itself
        if root == p or root == q:
            return root

        # Collect information from both subtrees
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # Both targets meet here for the first time
        if left and right:
            return root

        # Preserve the deeper LCA or propagate a target
        if left:
            return left

        if right:
            return right

        # Neither target was found
        return None