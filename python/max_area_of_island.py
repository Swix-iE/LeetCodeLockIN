class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        seen = set()
        m = len(grid)
        n = len(grid[0])
        max_area = 0
        
        def dfs(i,j):
            if i < 0 or i >= m or j < 0 or j >= n:
                return 0
            if grid[i][j] != 1 or (i,j) in seen:
                return 0
            
            seen.add((i,j))
            
            
            return (1 + dfs(i+1,j) + dfs(i-1,j) + dfs(i,j+1) + dfs(i,j-1))

        for i in range(m):
            for j in range(grid[n]):
                if grid[i][j] == 1:
                    if (i,j) not in seen:
                        cur_area = dfs(i,j)
                        max_area = max(max_area,cur_area)
        return max_area