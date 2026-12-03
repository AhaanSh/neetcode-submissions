class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        #treat list as a linked list and use fast and slow pointers to find the cycle 
        #then move from the start of the list while continuing to move the pointer in the cycle, when they meet that is the start of the cycle = duplicate 
        slow = fast = 0
        while True: 
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast: 
                break
        
        slow2 = 0
        while True: 
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow 



        