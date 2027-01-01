# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root.left and not root.right: return root.val

        def dfs(root, sortedN):
            if not root:
                return sortedN
            
            if root.left:
                dfs(root.left, sortedN)
            
            sortedN.append(root.val)
            
            if root.right:
                dfs(root.right, sortedN)
            
            return sortedN

        nodes = dfs(root, [])
        return nodes[k - 1]        
            

            

