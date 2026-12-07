# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # each level build a queue
        # for each parent track max till then 
        # node structure (self.val, path_max)
        q = deque()
        q.append((root, root.val))
        res = 1
        while q:
            node, path_max = q.popleft()
            if node is None:
                continue
            # get children of this node
            left_child = node.left
            right_child = node.right

            if left_child is not None and left_child.val >= path_max:
                res+=1
                q.append((left_child, left_child.val))
            else:
                q.append((left_child, path_max))

            if right_child is not None and right_child.val >= path_max:
                res+=1
                q.append((right_child, right_child.val))
            else:
                q.append((right_child, path_max))

        return res
