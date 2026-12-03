class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1 
        middle = len(nums) // 2

        while left <= right:
            middle = (right + left) // 2
            # middle = left + ((right - left) // 2) if doing in c++
            if nums[middle] == target:
                return middle
            elif nums[middle] > target:
                right = middle - 1
            else:
                left = middle + 1 
            
        
        return -1 

        