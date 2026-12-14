class Solution:
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            # Normal pyramids: bottom to top
            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if grid[i][j] == 1:
                        dp[i][j] = 1

                        if i + 1 < m and j - 1 >= 0 and j + 1 < n:
                            dp[i][j] += min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            )

                        ans += dp[i][j] - 1

            return ans

        normal = count(grid)

        # Inverse pyramids: reverse the grid
        grid.reverse()
        inverse = count(grid)

        return normal + inverse

        """
        :type grid: List[List[int]]
        :rtype: int
        """
        