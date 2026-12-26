class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        
        original_color = image[sr][sc]

        if original_color == color:
            return image

        rows = len(image)
        cols = len(image[0])

        def dfs(row, col):

            # Boundary check
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return

            # Check original color
            if image[row][col] != original_color:
                return

            # Mark as visited by changing color
            image[row][col] = color

            # Explore four directions
            dfs(row - 1, col)
            dfs(row + 1, col)
            dfs(row, col - 1)
            dfs(row, col + 1)

        dfs(sr, sc)

        return image


        