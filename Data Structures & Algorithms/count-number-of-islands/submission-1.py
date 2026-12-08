class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])

        visited = set()
        num = 0 

        def bfs(r, c):
            q = deque()
            q.append((r, c))
            visited.add((r, c))
            directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

            while q: 
                row, col = q.popleft()
                for dr, dc in directions: 
                    nr, nc = row + dr, col + dc
                    if nr >= 0 and nr < rows and nc >= 0 and nc < cols and grid[nr][nc] == '1' and (nr, nc) not in visited: 
                        q.append((nr, nc))
                        visited.add((nr, nc))


        for r in range(rows):
            for c in range(cols): 
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c)
                    num += 1
        
        return num











        