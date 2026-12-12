class Solution(object):
    def maxProduct(self, nums):
        m1 = 0
        m2 = 0
        for x in nums:
            ax = -x if x < 0 else x
            if ax > m1:
                m2 = m1
                m1 = ax
            elif ax > m2:
                m2 = ax
        return m1 * m2 * 100000