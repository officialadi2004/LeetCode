class Solution(object):
    def arrayChange(self, nums, operations):
        max_v = max(nums)
        for _, new_v in operations:
            if new_v > max_v:
                max_v = new_v

        pos = [0] * (max_v + 1)
        for i, v in enumerate(nums):
            pos[v] = i

        for old_v, new_v in operations:
            idx = pos[old_v]
            nums[idx] = new_v
            pos[new_v] = idx

        return nums