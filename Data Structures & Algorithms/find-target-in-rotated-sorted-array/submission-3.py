class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        
        while left <= right: 
            middle = left + ((right - left) // 2)
            if nums[middle] == target:
                return middle
            
            #check if the left side is sorted 
            elif nums[left] <= nums[middle]: 
                #check if target is within the left side 
                if nums[left] <= target < nums[middle]:
                    right = middle - 1
                else: 
                    left = middle + 1

            #right side is sorted
            else: 
                #see if target is in right side 
                if nums[right] >= target > nums[middle]:
                    left = middle + 1
                else: 
                    right = middle - 1
           
        return -1 