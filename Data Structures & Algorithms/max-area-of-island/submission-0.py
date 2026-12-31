class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        visited = set()
        q = deque()
        def bfs(r, c):
            q.append((r, c))
            visited.add((r, c))
            # let's add to the current area let's see how large it currently is.
            counter = 1
            while q:
                for i in range(len(q)):
                    row, col = q.popleft()
                    directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
                    for dr, dc in directions:
                        r, c = row + dr, col + dc
                        if (r in range(rows) and c in range(cols) and
                        grid[r][c] == 1 and (r, c) not in visited):
                            q.append((r, c))
                            visited.add((r, c))
                            counter += 1
            return counter 
        
        area = 0
        best = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (row, col) not in visited:
                    area = bfs(row, col)
                    if area > best:
                        best = area
        return best
        