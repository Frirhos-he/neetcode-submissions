# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def validate(self, root: Optional[TreeNode], min_value: float, max_value: float) -> bool:
        if root is None:
            return True
        
        if root.val <= min_value or root.val >= max_value:
            return False
        return (self.validate(root.left, min_value,root.val) and self.validate(root.right, root.val, max_value))


    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.validate(root,float('-inf'), float('inf'))
