class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        if not grid:
            return 0

        rows = len(grid)
        cols = len(grid[0])

        visited = [[0 for _ in range(cols)] for _ in range(rows)]
        maxArea = 0

        def bfs(startR, startC):
            queue = deque([(startR, startC)])
            visited[startR][startC] = 1

            count = 1

            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

            while queue:
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        grid[nr][nc] == 1 and
                        visited[nr][nc] == 0):

                        visited[nr][nc] = 1
                        count += 1
                        queue.append((nr, nc))

            return count

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and visited[r][c] == 0:
                    area = bfs(r, c)
                    maxArea = max(maxArea, area)

        return maxArea
