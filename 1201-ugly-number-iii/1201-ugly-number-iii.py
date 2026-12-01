try:
    from math import gcd
except ImportError:
    from fractions import gcd

class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        ab = (a * b) // gcd(a, b)
        ac = (a * c) // gcd(a, c)
        bc = (b * c) // gcd(b, c)
        abc = (ab * c) // gcd(ab, c)

        min_v = a if a < b else b
        if c < min_v:
            min_v = c

        lo = min_v
        hi = n * min_v
        if hi > 2000000000:
            hi = 2000000000

        while lo < hi:
            mid = (lo + hi) >> 1
            cnt = (
                mid // a
                + mid // b
                + mid // c
                - mid // ab
                - mid // ac
                - mid // bc
                + mid // abc
            )
            if cnt < n:
                lo = mid + 1
            else:
                hi = mid

        return lo