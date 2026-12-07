# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return None 

        idx = {val : idx for idx, val in enumerate(inorder)}
        l = 0

        def dfs(left, right):
            nonlocal l 
            if left > right:
                return None 
            
            node = TreeNode(preorder[l])
            l += 1
            node.left = dfs(left, idx[node.val] - 1)
            node.right = dfs(idx[node.val] + 1, right)
            return node
        
        return dfs(0, len(preorder) - 1)




        

        