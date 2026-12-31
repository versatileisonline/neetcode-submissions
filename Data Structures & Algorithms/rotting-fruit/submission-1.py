class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # inputs are 0, 1 and 2, empty, fresh, rotten respectively
        # every minute, fresh fruit becomes rotten if adjacent (non diagnol)
        # output is minimum number of mins that must elapse until no fresh fruits remaining
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        time, fresh = 0, 0
        q = deque()
        # pre check, let's change based on if the current grid is fresh or not 
        for r in range(rows):
            for c in range(cols):
                # change the fresh status
                if grid[r][c] == 1:
                    fresh += 1
                # append the rotten ones
                if grid[r][c] == 2:
                    q.append([r, c])
        # continue while the q exists, has a length and also if fresh even exists
        while q and fresh > 0:
            for i in range(len(q)):
                # pop the current layer we're at
                row, col = q.popleft()
                # get all directions for said regular banana/orange
                directions = [[1,0], [0, 1], [-1, 0], [0, -1]]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    if (r < 0 or r == len(grid) or c < 0 or c == len(grid[0]) or grid[r][c] != 1):
                        continue
                    # change the current one to rotten
                    grid[r][c] = 2
                    q.append([r, c])
                    fresh -= 1
            time += 1

        return time if fresh == 0 else -1




        