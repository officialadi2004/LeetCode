class Solution(object):
    def maximumSaleItems(self, items, budget):
        n = len(items)
        min_p = min(p for _, p in items)
        if budget < min_p:
            return 0

        # 1. Harmonic sieve in O(N log N) over flat integer arrays to count multiples
        cnt = [0] * (n + 1)
        for f, _ in items:
            cnt[f] += 1

        mult_cnt = [0] * (n + 1)
        for f in xrange(1, n + 1):
            if cnt[f]:
                total = 0
                for m in xrange(f, n + 1, f):
                    total += cnt[m]
                mult_cnt[f] = total - 1

        del cnt

        # 2. Collect only profitable 2-copy bundles: (price, available_bonus_copies)
        # Any item with price >= 2 * min_p is never better than buying two copies at min_p
        limit_p = min_p << 1
        bundles = []
        append = bundles.append
        for f, p in items:
            c = mult_cnt[f]
            if c > 0 and p < limit_p:
                append((p, c))

        del mult_cnt
        bundles.sort()

        # 3. Greedy allocation of 2-copy bundles from cheapest to most expensive
        rem = budget
        ans = 0
        last_p = 0

        for p, c in bundles:
            if rem < p:
                break
            take = rem // p
            if take > c:
                take = c
            ans += take << 1
            rem -= take * p
            last_p = p

        # Fill remaining budget with single copies of the cheapest item (min_p)
        best = ans + (rem // min_p)

        # Boundary check: refunding 1 last bundle of cost last_p
        if last_p:
            alt = (ans - 2) + ((rem + last_p) // min_p)
            if alt > best:
                best = alt

        return best