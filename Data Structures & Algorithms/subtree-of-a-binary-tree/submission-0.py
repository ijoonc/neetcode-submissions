# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(tree1, tree2):
            if not tree1 or not tree2:
                return tree1 == tree2
            
            if tree1.val != tree2.val: return False
            left = sameTree(tree1.left, tree2.left)
            right = sameTree(tree1.right, tree2.right)

            return left and right

        def dfs(r, sr):
            if not sr: return True
            if not r: return False

            if sameTree(r, sr): return True
            
            left = dfs(r.left, sr)
            right = dfs(r.right, sr)
            return left or right
        
        return dfs(root, subRoot)