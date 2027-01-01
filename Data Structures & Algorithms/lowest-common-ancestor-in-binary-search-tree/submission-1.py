# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val < q.val: 
            lower = p
            higher = q
        else:
            lower = q
            higher = p

        def dfs(root, lower, higher):
            if not root:
                return TreeNode(-1, None, None)
            
            if lower.val <= root.val <= higher.val:
                return root
            
            if root.val < lower.val:
                return dfs(root.right, lower, higher)
            
            if higher.val < root.val:
                return dfs(root.left, lower, higher)
            
        return dfs(root, lower, higher)

    # Time: O(n)
    # Space: O(h)
            


