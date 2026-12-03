# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def traversal(root: Optional[TreeNode]) -> [int]:
            if root == None:
                return []
            left = traversal(root.left)
            right = traversal(root.right)
            return [*left, root.val, *right]

        tr = traversal(root)
        return tr[k-1]