class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        if not pairs:
            return s

        n = len(s)
        parent = list(range(n))
        size = [1] * n

        # 1. Iterative DSU with path halving and union by size
        for a, b in pairs:
            while parent[a] != a:
                parent[a] = parent[parent[a]]
                a = parent[a]
            while parent[b] != b:
                parent[b] = parent[parent[b]]
                b = parent[b]
            if a != b:
                if size[a] < size[b]:
                    a, b = b, a
                parent[b] = a
                size[a] += size[b]

        del size

        # 2. Group indices by DSU root using flat linked-list arrays (zero list-of-lists)
        head = [-1] * n
        nxt = [-1] * n
        for i in range(n - 1, -1, -1):
            r = i
            while parent[r] != r:
                parent[r] = parent[parent[r]]
                r = parent[r]
            nxt[i] = head[r]
            head[r] = i

        del parent

        # 3. Counting sort characters per component directly into a mutable bytearray
        res = bytearray(s.encode("ascii"))
        cnt = [0] * 26

        for r in range(n):
            idx = head[r]
            if idx == -1 or nxt[idx] == -1:
                continue

            cur = idx
            while cur != -1:
                cnt[res[cur] - 97] += 1
                cur = nxt[cur]

            cur = idx
            for c in range(26):
                freq = cnt[c]
                if freq:
                    cnt[c] = 0
                    ch = 97 + c
                    for _ in range(freq):
                        res[cur] = ch
                        cur = nxt[cur]

        return res.decode("ascii")