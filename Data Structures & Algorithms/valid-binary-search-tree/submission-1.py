# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def is_valid(node: Optional[TreeNode], min_val: int, max_val: int) -> bool:
            if not node:
                return True
            
            return min_val < node.val < max_val and is_valid(node.left, min_val, min(max_val, node.val)) and is_valid(node.right, max(min_val, node.val), max_val)

        return is_valid(root, float('-inf'), float('inf'))