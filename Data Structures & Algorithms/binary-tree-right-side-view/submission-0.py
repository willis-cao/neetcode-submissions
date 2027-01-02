# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # it feels like it would just be taking all the rights
        # and no lefts?
        # surely it's not more complicated than that?
        # oh, sometimes we take lefts if there are no rights to take...
        # take all lefts
        # if there is no left, take a right
        # ohh shit i saw saw example 2
        # this is actually BFS keeping the last element in each level

        if not root:
            return []

        output = []
        
        queue = deque([root])

        while queue:
            level_size = len(queue)

            for i in range(level_size):
                node = queue.popleft()
                if i == level_size - 1:
                    output.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return output
