class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        ans = []
        subsets = []
        candidates.sort() 

        def backtrack(currSum, idx):
            if currSum == target: 
                ans.append(subsets.copy())
                return 
            if idx >= len(candidates) or currSum > target:
                return 
            
            subsets.append(candidates[idx])
            backtrack(candidates[idx] + currSum, idx + 1)
            subsets.pop()

            #need to skip duplicates, since we sorted they are next to each other
            nxtIdx = idx + 1
            while nxtIdx < len(candidates) and candidates[nxtIdx] == candidates[idx]:
                nxtIdx += 1
            
            backtrack(currSum, nxtIdx)
        
        backtrack(0, 0)
        return ans
        