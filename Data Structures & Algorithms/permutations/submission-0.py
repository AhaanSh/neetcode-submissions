class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        ans = []
        perm = []
        taken = [False for i in range(len(nums))]

        def backtrack():
            if len(perm) == len(nums):
                ans.append(perm.copy())
                return 
            
            for i in range(len(nums)):
                if taken[i] == False:
                    perm.append(nums[i])
                    taken[i] = True
                    backtrack()
                    perm.pop()
                    taken[i] = False
        
        backtrack()
        return ans 

        