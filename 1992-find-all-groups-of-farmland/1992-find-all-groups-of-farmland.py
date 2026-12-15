class Solution(object):
    def findFarmland(self, land):
        m = len(land)
        n = len(land[0])
        res = []
        append = res.append

        for r in range(m):
            row = land[r]
            prev_row = land[r - 1] if r > 0 else None
            c = 0
            while c < n:
                if row[c] == 1:
                    if prev_row is None or prev_row[c] == 0:
                        # (r, c) is guaranteed top-left because we jump c past each rectangle
                        c2 = c
                        while c2 + 1 < n and row[c2 + 1] == 1:
                            c2 += 1
                        r2 = r
                        while r2 + 1 < m and land[r2 + 1][c] == 1:
                            r2 += 1
                        append([r, c, r2, c2])
                        c = c2 + 2
                    else:
                        # Interior row of a rectangle already recorded above; skip across its width
                        while c < n and row[c] == 1:
                            c += 1
                        c += 1
                else:
                    c += 1

        return res