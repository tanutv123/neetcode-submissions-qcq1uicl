class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        directions = [[1, 0], [0, 1]]
        dp = [[1] * n for _ in range(m)]
        q = deque([[0, 0]])
        visit = set()
        while q:
            r, c = q.popleft()
            if (r, c) in visit:
                continue
            visit.add((r, c))
            left = dp[r][c - 1] if c - 1 >= 0 else 0
            above = dp[r - 1][c] if r - 1 >= 0 else 0
            dp[r][c] = max(dp[r][c], left + above)
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if min(nr, nc) < 0 or nr >= m or nc >= n or (nr, nc) in visit:
                    continue
                q.append([nr, nc])
        return dp[-1][-1]