from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        ans = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    area = self.bfs(grid, r, c, rows, cols)
                    if area > ans:
                        ans = area
        
        return ans
    
    def bfs(self, grid: List[List[int]], r: int, c: int, rows: int, cols: int) -> int:
        queue = deque([(r, c)])
        grid[r][c] = 0
        area = 1
        
        while queue:
            r, c = queue.popleft()

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows and
                    0 <= nc < cols and
                    grid[nr][nc] == 1
                ):
                    grid[nr][nc] = 0
                    area += 1
                    queue.append((nr, nc))
        
        return area