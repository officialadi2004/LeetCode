class Solution(object):
    def maxProfit(self, n, edges, score):
        if not edges:
            s = sorted(score)
            return sum(s[i] * (i + 1) for i in range(n))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full = (1 << n) - 1
        dp = [-1] * (full + 1)
        dp[0] = 0

        bits = [1 << i for i in range(n)]

        # 11-bit popcount lookup table (covers 22-bit masks in 2 lookups)
        half = (n + 1) >> 1
        tbl_mask = (1 << half) - 1
        pop = [0] * (tbl_mask + 1)
        for m in range(1, tbl_mask + 1):
            pop[m] = pop[m >> 1] + (m & 1)

        for mask in range(full):
            cur = dp[mask]
            if cur == -1:
                continue

            pos = pop[mask & tbl_mask] + pop[mask >> half] + 1

            for i in range(n):
                b = bits[i]
                if not (mask & b) and (mask & prereq[i]) == prereq[i]:
                    nxt = mask | b
                    val = cur + score[i] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[full]