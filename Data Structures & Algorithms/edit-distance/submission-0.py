class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        OPT = {} #(i, j)
        dist = 0
        def dfs(i, j):
            if i == m:
                return n - j
            if j == n:
                return m - i

            if (i, j) in OPT:
                return OPT[(i,j)]

            if word1[i] == word2[j]:
                OPT[(i, j)]= dfs(i+1, j+1)

            else:
                ins = dfs(i, j + 1)
                dele = dfs (i + 1, j)
                rep = dfs(i+1, j+1)

                OPT[(i,j)] = 1 + min(ins, dele, rep)

            return OPT[(i, j)]

        return dfs(0,0)
            