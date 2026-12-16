class Solution(object):
    def longestSubarray(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        best = 1
        prev_len = 0
        start = 0

        while start < n:
            end = start
            while end + 1 < n and nums[end] <= nums[end + 1]:
                end += 1

            cur_len = end - start + 1
            if cur_len > best:
                best = cur_len

            if prev_len > 0:
                # Option 1: Extend previous run or prepend to current run by replacing 1 element
                cand = (prev_len if prev_len > cur_len else cur_len) + 1
                if cand > best:
                    best = cand

                # Option 2: Replace start - 1 (last of prev run) or start (first of cur run) to merge both runs
                if (
                    prev_len == 1
                    or nums[start - 2] <= nums[start]
                    or cur_len == 1
                    or nums[start - 1] <= nums[start + 1]
                ):
                    merged = prev_len + cur_len
                    if merged > best:
                        best = merged

            prev_len = cur_len
            start = end + 1

        return best