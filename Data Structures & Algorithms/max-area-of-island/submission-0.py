class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return 0

            if grid[r][c] == 0:
                return 0
            grid[r][c] = 0

            up = dfs(r-1, c)
            down = dfs(r+1, c)
            right = dfs(r, c+1)
            left = dfs(r, c-1)

            return 1 + (left + right + up + down)
        maxCount = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    maxCount = max(maxCount, dfs(r,c))
        return maxCount

        


            
        