# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        if not root:
            return True 
        
        stack = deque()
        curr = root
        prev = float('-inf')

        #inorder traversal and check if increasing 
        while stack or curr: 
            while curr: 
                stack.append(curr)
                curr = curr.left 
            
            top = stack.pop() 
            if top.val <= prev:
                return False
            
            prev = top.val
            curr = top.right 
        
        return True 
            
            
            
