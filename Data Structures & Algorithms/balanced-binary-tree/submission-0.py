# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def check(root: Optional[TreeNode]) -> (int, bool):
            if root == None:
                return (0, True)
            else:
                l, l_valid = check(root.left)
                if not l_valid:
                    return (l, False)
                r, r_valid = check(root.right)
                if not r_valid:
                    return (r, False)
                return (1+max(l,r), abs(l-r)<2)
        maxH, status = check(root)
        return status