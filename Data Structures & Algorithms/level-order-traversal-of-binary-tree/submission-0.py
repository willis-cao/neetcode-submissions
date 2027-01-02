# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        output = []

        def bfs(node: Optional[TreeNode], level: int = 0):
            nonlocal output
            if not node:
                return
            if level > len(output) - 1:
                output.append([node.val])
            else:
                output[level].append(node.val)
            bfs(node.left, level + 1)
            bfs(node.right, level + 1)

        bfs(root)
        return output