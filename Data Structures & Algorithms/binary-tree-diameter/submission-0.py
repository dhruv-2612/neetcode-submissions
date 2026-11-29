# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dia(self, root: Optional[TreeNode]) -> (int, int):
        if root == None:
            return (0, 0)
        else:
            dl, l = self.dia(root.left)
            dr, r = self.dia(root.right)
            return (max(dl, dr, (l+r)), 1+max(l,r))

    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        maxD, h = self.dia(root)
        return maxD

        