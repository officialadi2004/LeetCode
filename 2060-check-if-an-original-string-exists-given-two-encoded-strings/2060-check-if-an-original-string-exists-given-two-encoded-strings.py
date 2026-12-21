class Solution(object):
    def possiblyEquals(self, s1, s2):
        n1 = len(s1)
        n2 = len(s2)

        # Precompute bitmask constants for diff in [-OFFSET, OFFSET]
        OFFSET = 1000
        ZERO_BIT = 1 << OFFSET
        # LOW_MASK covers diff <= 0 (bits 0 .. OFFSET)
        LOW_MASK = (1 << (OFFSET + 1)) - 1
        # HIGH_MASK covers diff >= 0 (bits OFFSET .. 2*OFFSET)
        HIGH_MASK = ((1 << (OFFSET + 1)) - 1) << OFFSET

        def parse_runs(s, n):
            # For each index i, if s[i] is a digit, store all (next_i, numeric_value)
            runs = [None] * n
            for i in range(n):
                c = ord(s[i])
                if c <= 57:  # '9'
                    lst = []
                    val = 0
                    j = i
                    while j < n and ord(s[j]) <= 57:
                        val = val * 10 + (ord(s[j]) - 48)
                        j += 1
                        lst.append((j, val))
                    runs[i] = lst
            return runs

        runs1 = parse_runs(s1, n1)
        runs2 = parse_runs(s2, n2)

        # dp[i][j] is a bitmask of all reachable diffs at (i, j)
        dp = [[0] * (n2 + 1) for _ in range(n1 + 1)]
        dp[0][0] = ZERO_BIT

        for i in range(n1 + 1):
            r1 = runs1[i] if i < n1 else None
            c1 = s1[i] if i < n1 else ""
            row = dp[i]

            for j in range(n2 + 1):
                mask = row[j]
                if not mask:
                    continue

                # 1. Expand digit run in s1 when diff <= 0 (s2 has >= s1 chars queued)
                if r1 is not None:
                    sub = mask & LOW_MASK
                    if sub:
                        for ni, val in r1:
                            dp[ni][j] |= sub << val

                # 2. Expand digit run in s2 when diff >= 0 (s1 has >= s2 chars queued)
                r2 = runs2[j] if j < n2 else None
                if r2 is not None:
                    sub = mask & HIGH_MASK
                    if sub:
                        for nj, val in r2:
                            row[nj] |= sub >> val

                # 3. Handle letter at s1[i]
                if i < n1 and r1 is None:
                    # Match letter against s2's pending wildcard (diff < 0 -> diff + 1)
                    neg = mask & (LOW_MASK >> 1)
                    if neg:
                        dp[i + 1][j] |= neg << 1

                # 4. Handle letter at s2[j]
                if j < n2 and r2 is None:
                    # Match letter against s1's pending wildcard (diff > 0 -> diff - 1)
                    pos = mask & (HIGH_MASK << 1)
                    if pos:
                        row[j + 1] |= pos >> 1

                # 5. Match literal characters when diff == 0
                if i < n1 and j < n2 and r1 is None and r2 is None:
                    if (mask & ZERO_BIT) and c1 == s2[j]:
                        dp[i + 1][j + 1] |= ZERO_BIT

        return bool(dp[n1][n2] & ZERO_BIT)