# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: TreeNode | None) -> int:

        # Brute Force
        # def rec(node, parentTaken):

        #     if node is None:
        #         return 0
            
        #     if parentTaken:
        #         return rec(node.left, False) + rec(node.right, False)
        #     else:
        #         return max(rec(node.left, True)+rec(node.right, True)+node.val, rec(node.left, False) + rec(node.right, False))
        # return rec(root, False)

        def rec(node):

            if node is None:
                return (0, 0)
            
            l = rec(node.left)
            r = rec(node.right)
            return (node.val+l[1]+r[1], max(l)+max(r))

        return max(rec(root))
