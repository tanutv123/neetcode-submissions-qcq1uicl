class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        if len(word1) < len(word2):
            word1, word2 = word2, word1
        memo = {}
        def dfs(i, j, op):
            if j == len(word2):
                return op + len(word1) - i
            if i == len(word1):
                return dfs(i, j + 1, op + 1)
            key = (i, j, op)
            if key in memo:
                return memo[key]

            if word1[i] == word2[j]:
                res = dfs(i + 1, j + 1, op)
            else:
                res = min(dfs(i + 1, j + 1, op + 1), dfs(i + 1, j, op + 1), dfs(i + 1, j + 1, op + 1))
            memo[key] = res
            return res
        return dfs(0, 0, 0)
