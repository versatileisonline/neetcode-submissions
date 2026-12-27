# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # return diameter, which is the length of the longest path between any two nodes within the tree. doesn't have to pass through the root.

        # the length is the number of edges between the nodes, can't include the same node twice
        if not root:
            return
        self.max_diameter = 0
        
        def getHeight(node):
            if not node:
                return 0
            
            left_side = getHeight(node.left)
            right_side = getHeight(node.right)

            self.max_diameter = max(self.max_diameter, left_side + right_side)
            return max(left_side, right_side) + 1
        getHeight(root)

        return self.max_diameter 
            
        