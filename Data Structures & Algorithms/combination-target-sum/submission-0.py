class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans = []
        subset = []

        def backtrack(currSum, i):
            if i >= len(nums) or currSum > target:
                return 
            if currSum == target: 
                ans.append(subset.copy())
                return 
           
            subset.append(nums[i])
            backtrack(currSum + nums[i], i)
            subset.pop()
            backtrack(currSum, i + 1)
        
        backtrack(0, 0)
        return ans

        