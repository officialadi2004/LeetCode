class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)
        if n > m:
            return False

        # 1. Earliest index in t matching s[0..i]
        pref = [m] * n
        j = 0
        for i in range(n):
            ch = s[i]
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        # Already a subsequence with 0 replacements
        if pref[n - 1] < m:
            return True

        # 2. Latest index in t matching s[i..n-1]
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            ch = s[i]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # 3. Check if replacing s[i] leaves at least 1 character in t between pref[i-1] and suff[i+1]
        for i in range(n):
            L = -1 if i == 0 else pref[i - 1]
            if L >= m:
                break
            R = m if i == n - 1 else suff[i + 1]
            if L + 1 < R:
                return True

        return False