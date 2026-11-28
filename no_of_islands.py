class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        c = 0
        seen = set()
        
        def dfs(row, col):
    
            if row < 0 or row >= len(grid) or col < 0 or col >= len(grid[row]):
                return
            if grid[row][col] == "0" or (row, col) in seen:
                return
            
            seen.add((row, col))

            dfs(row, col + 1)
            dfs(row, col - 1)
            dfs(row + 1, col)
            dfs(row - 1, col)

        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if (row, col) not in seen:
                    if grid[row][col] == "1":
                        c += 1
                        dfs(row, col)

        return c

grid = [
    ["1", "1", "0"],
    ["0", "1", "0"],
    ["0", "1", "1"]
]

res = Solution().numIslands(grid)
print(res)