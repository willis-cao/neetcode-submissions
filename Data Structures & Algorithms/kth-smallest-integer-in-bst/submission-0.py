# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # what we're really looking for is to write the BST in order?
        # in-order traversal?
        # with a focus on the left-most element (smallest)

        answer = None

        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal k, answer
            if not node:
                return
            
            dfs(node.left)
            k -= 1
            if k == 0:
                answer = node.val
                return
            dfs(node.right)

        dfs(root)
        return answer
        