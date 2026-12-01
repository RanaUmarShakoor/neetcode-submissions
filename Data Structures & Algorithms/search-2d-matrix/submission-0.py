class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        n = len(matrix)

        for k in range(n):
            nums = matrix[k]
            i = 0
            j = len(nums) - 1

            while i <= j:
                m = (i + j) // 2
                
                if nums[m] == target:
                    return True
                elif nums[m] < target:
                    i = m + 1
                else:
                    j = m - 1

        return False