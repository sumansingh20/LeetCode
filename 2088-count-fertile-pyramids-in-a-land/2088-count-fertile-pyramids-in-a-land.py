class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_one_dir(mat: list[list[int]]) -> int:
            rows = len(mat)
            cols = len(mat[0])
            dp = [[0] * cols for _ in range(rows)]
            total = 0

            for r in range(rows - 1, -1, -1):
                for c in range(cols):
                    if mat[r][c] == 0:
                        dp[r][c] = 0
                    elif r + 1 < rows and c - 1 >= 0 and c + 1 < cols:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1],
                        )
                        total += dp[r][c] - 1
                    else:
                        dp[r][c] = 1

            return total

        normal = count_one_dir(grid)
        inverse = count_one_dir(grid[::-1])
        return normal + inverse