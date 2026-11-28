class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        def binarySearchRow(row: List[int], target: int) -> bool:
            l, r = 0, len(row) - 1
            while l <= r:
                mid = l + ((r-l) // 2)
                if row[mid] == target:
                    return True
                elif row[mid] > target:
                    r = mid - 1
                else:
                    l = mid + 1
            return False
        
        
        # Binary search to find the correct row, then send it to helper
        ROWS, COLS = len(matrix), len(matrix[0])
        
        rowToSearch = -1
        first, last = 0, len(matrix) - 1
        
        while first <= last:
            midRow = first + ((last - first) // 2)
            if matrix[midRow][0] <= target and target <= matrix[midRow][COLS - 1]:
                rowToSearch = midRow
                break
            elif target > matrix[midRow][COLS - 1]:
                first = midRow + 1
            else:
                last = midRow - 1

        return binarySearchRow(row = matrix[rowToSearch], target = target)


        
