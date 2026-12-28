class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = i - v if i > v else 0
                r = i + v + 1
                diff[l] += 1
                if r < n:
                    diff[r] -= 1

        cov = 0
        ans = 0
        i = 0
        while i < n:
            cov += diff[i]
            if cov == 0:
                ans += 1
                if i + 1 < n:
                    cov += diff[i + 1]
                if i + 2 < n:
                    cov += diff[i + 2]
                i += 3
            else:
                i += 1

        return ans