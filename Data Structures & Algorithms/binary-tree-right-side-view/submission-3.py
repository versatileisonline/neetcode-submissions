# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # bfs, we first have an initialization of the queue with just the root.
        # it's possible that there isn't a root. we also initialize our array result in which we'll append our right side view for. 
        result = []
        search = deque([root])
        # while the queue exists
        # how this will work is, we will go level by level and pop the left most node, as the right most node will be the right side view. 
        while search:
            # initialize the right side to none
            rightSide = None
            # get the length of the current queue, as the current queue length is just the one layer we'll be working with 
            length = len(search)
            # now let's look at the nodes
            for i in range(length):
                node = search.popleft()
                # now append the left and right side accordingly
                if node:
                    rightSide = node
                    search.append(node.left)
                    search.append(node.right)
            if rightSide:
                result.append(rightSide.val)
        return result






        