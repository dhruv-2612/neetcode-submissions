# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return None
        mx = root.val
        def getPathSum(root: Optional[TreeNode]) -> int:
            nonlocal mx
            if root == None:
                return 0
            left = max(0, getPathSum(root.left))
            right = max(0, getPathSum(root.right))
            rt = root.val
            mx = max(mx, (left + right + rt))
            return max(left+rt, right+rt)
        getPathSum(root)
        return mx
