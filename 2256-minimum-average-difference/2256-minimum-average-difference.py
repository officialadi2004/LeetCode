class Solution(object):
    def minimumAverageDifference(self, nums):
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        min_diff = total + 1
        best_idx = 0

        for i in range(n - 1):
            left_sum += nums[i]
            l_avg = left_sum // (i + 1)
            r_avg = (total - left_sum) // (n - 1 - i)
            diff = l_avg - r_avg if l_avg >= r_avg else r_avg - l_avg
            if diff < min_diff:
                if diff == 0:
                    return i
                min_diff = diff
                best_idx = i

        if total // n < min_diff:
            return n - 1
        return best_idx