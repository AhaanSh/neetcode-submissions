# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: 
            return [] 

        q = deque()
        q.append(root)
        ans = []

        while q:
            size = len(q)
            lvl = []
            for i in range(size):
                top = q.popleft()
                lvl.append(top.val)
                if top.left:
                    q.append(top.left)
                if top.right: 
                    q.append(top.right)
            ans.append(lvl)
        
        return ans 
                


        