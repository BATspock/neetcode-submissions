class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        rows, cols = m, n
        OPT = [[1]*cols]*rows

        for r in range(1, rows):
            for c in range(1, cols):
                OPT[r][c] = OPT[r-1][c] + OPT[r][c-1]

        return OPT[rows-1][cols-1]