# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        #keep a running max while doing dfs checking if the current node is greater than the running max, if so it is a good node 
        if not root: 
            return []
        
        stack = deque() 
        stack.append((root, root.val))
        ans = 0

        while stack: 
            top = stack.pop()
            maxSoFar = top[1]
            node = top[0]
            if node.val >= maxSoFar: 
                ans += 1
            maxSoFar = max(node.val, maxSoFar)
            if node.left: 
                stack.append((node.left, maxSoFar))
            if node.right: 
                stack.append((node.right, maxSoFar))
        
        return ans
            
            

        