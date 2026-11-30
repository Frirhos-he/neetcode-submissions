# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root: TreeNode, val:int):
        if root is None:
            return 0
        counter = 0
        if root.val >= val:
            counter+=1
        max_value = max(val, root.val)
        counter+=self.dfs(root.left, max_value)
        counter+=self.dfs(root.right, max_value)
        return counter

    def goodNodes(self, root: TreeNode) -> int:
        return  self.dfs(root,float("-inf"))