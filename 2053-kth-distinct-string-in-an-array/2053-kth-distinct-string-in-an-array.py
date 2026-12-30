class Solution(object):
    def kthDistinct(self, arr, k):
        seen = set()
        dup = set()
        seen_add = seen.add
        dup_add = dup.add

        for s in arr:
            if s in seen:
                dup_add(s)
            else:
                seen_add(s)

        for s in arr:
            if s not in dup:
                k -= 1
                if k == 0:
                    return s
        return ""