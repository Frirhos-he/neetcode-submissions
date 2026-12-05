class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left_row_index, right_row_index = 0, len(matrix) - 1
        
        while left_row_index <= right_row_index:
            half_row_index = (right_row_index - left_row_index) // 2 + left_row_index
            if matrix[half_row_index][0] > target:
                right_row_index = half_row_index - 1
            elif matrix[half_row_index][-1] < target:
                left_row_index = half_row_index + 1
            else:
                break
        print(half_row_index, left_row_index, right_row_index)
        left_col_index, right_col_index = 0, len(matrix[half_row_index]) - 1
        
        while left_col_index <= right_col_index:
            half_col_index = (right_col_index - left_col_index) // 2 + left_col_index
            half_col_value = matrix[half_row_index][half_col_index]
            print(half_col_index,half_col_value)
            if matrix[half_row_index][half_col_index] == target:
                return True
            if matrix[half_row_index][half_col_index] > target:
                right_col_index = half_col_index - 1
            elif matrix[half_row_index][half_col_index] < target:
                left_col_index = half_col_index + 1
            else:
                return False
        return False