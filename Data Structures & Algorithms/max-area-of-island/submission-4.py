class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:





        rows = len(grid)
        cols = len(grid[0])
        maxSize = 0
        


        def sink(row, col):
            #base case
            size = 0
            if row < 0 or row >= rows or col< 0 or col >= cols or grid[row][col] == 0:
                return 0
            else:
                size += 1
                grid[row][col] = 0
                size +=sink(row, col-1)
                size +=sink(row-1, col)
                size +=sink(row+1,col)
                size +=sink(row, col+1)
            return size



        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    continue
                else:
                    maxSize = max(maxSize,sink(row,col))


        return maxSize
        