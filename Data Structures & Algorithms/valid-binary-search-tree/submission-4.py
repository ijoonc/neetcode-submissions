# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(root, low, high):
            if not root: return True
            if not root.left and not root.right: return True

            left, right = False, False
            if root.left:
                if low < root.left.val < root.val:
                    left = dfs(root.left, low, root.val)
            else:
                left = True
            
            if root.right:
                if high > root.right.val > root.val:
                    right = dfs(root.right, root.val, high)
            else:
                right = True
            
            return left and right
            
        return dfs(root, float("-inf"), float("inf"))





