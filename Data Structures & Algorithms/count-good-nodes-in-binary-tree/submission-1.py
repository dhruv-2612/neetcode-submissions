# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def res(root: TreeNode, mx: int) -> int:
            if root == None:
                return 0
            total = 0
            if root.val >= mx:
                total+=1
            total+= res(root.left, max(mx, root.val)) + res(root.right, max(mx, root.val))
            return total
        return res(root, root.val)