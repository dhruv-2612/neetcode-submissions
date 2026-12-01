# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root == None:
            return []
        res = []
        q = [root]
        while q:
            res.append(q[-1].val)
            nodes, q = q, []
            for node in nodes:
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res            

