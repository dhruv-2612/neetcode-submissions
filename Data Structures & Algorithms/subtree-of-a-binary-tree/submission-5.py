# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p==None and q==None:
            return True
        elif p==None or q==None:
            return False
        elif p.val!=q.val:
            return False
        else:
            l = self.isSameTree(p.left, q.left)
            if not l:
                return False
            r = self.isSameTree(p.right, q.right)
            if not r:
                return False
            return (l and r)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root == None and subRoot == None:
            return True
        elif root == None or subRoot == None:
            return False
        
        rt, l, r = False, False, False

        if root.val == subRoot.val:
            rt = self.isSameTree(root, subRoot)
        if root.left:
            l = self.isSubtree(root.left, subRoot)
        if root.right:
            r = self.isSubtree(root.right, subRoot)
        return (rt or l or r)
        