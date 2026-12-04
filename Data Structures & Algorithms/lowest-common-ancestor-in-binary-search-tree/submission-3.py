# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if not root: 
            return root 
        
        left, right = min(p.val, q.val), max(p.val, q.val)
        if root.left and root.left.val == left and root.right and root.right.val == right: 
            return root 
        if left < root.val and right < root.val: 
            return self.lowestCommonAncestor(root.left, p, q)
        if left > root.val and right > root.val:
            return self.lowestCommonAncestor(root.right, p, q)

        return root