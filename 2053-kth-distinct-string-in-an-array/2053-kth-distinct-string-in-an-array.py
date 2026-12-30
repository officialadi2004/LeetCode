class Solution(object):
    def kthDistinct(self, arr, k):
        count = arr.count
        for s in arr:
            if count(s) == 1:
                k -= 1
                if k == 0:
                    return s
        return ""