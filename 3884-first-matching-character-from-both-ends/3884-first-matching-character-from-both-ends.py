class Solution(object):
    def firstMatchingIndex(self, s):
        return next((i for i in range((len(s) + 1) >> 1) if s[i] == s[~i]), -1)