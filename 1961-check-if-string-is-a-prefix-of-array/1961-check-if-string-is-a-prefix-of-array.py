class Solution(object):
    def isPrefixString(self, s, words):
        n = len(s)
        i = 0
        for w in words:
            if not s.startswith(w, i):
                return False
            i += len(w)
            if i == n:
                return True
        return False