class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island_count = 0

        rows = len(grid) 
        cols = len(grid[0]) 

        def sink(row,col):
            if row < 0 or row >= rows or col <0 or col >= cols or grid[row][col] == "0":
                return
            else:
                grid[row][col] = "0"
                sink(row,col-1)
                sink(row-1,col)
                sink(row+1,col)
                sink(row,col+1)


        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "0":
                    continue
                else:
                    island_count += 1
                    sink(i,j)

        return island_count
        

        



    
        