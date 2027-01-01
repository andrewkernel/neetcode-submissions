# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        

        def dfs(node, curMin, curMax):
            if not node:
                return True
            
            if node.val <= curMin or node.val >= curMax:
                return False
            

            left = dfs(node.left, curMin, node.val)
            right = dfs(node.right, node.val, curMax)

            return left and right
        return dfs(root, float('-inf'), float('inf'))
        
        