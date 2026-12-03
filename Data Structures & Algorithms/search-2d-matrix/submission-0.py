class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        top, bottom = 0, rows - 1
        foundRow = False
        middleR = 0 

        while top <= bottom:
            middleR = top + ((bottom - top) // 2)
            if target >= matrix[middleR][0] and target <= matrix[middleR][cols - 1]:
                foundRow = True
                break  
            elif target < matrix[middleR][0]:
                bottom = middleR - 1
            else:
                top = middleR + 1
         
        if not foundRow: 
            return False 
        
        #now run binary search on foundRow
        left, right = 0, cols - 1
        while left <= right: 
            middleC = left + ((right - left) // 2)
            if matrix[middleR][middleC] == target:
                return True 
            elif matrix[middleR][middleC] > target:
                right = middleC - 1
            else: 
                left = middleC + 1
        
        return False 


        



        