class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        n = len(s)
        m = len(sub)
        if m > n:
            return False

        # 1. Build 128-bit adjacency mask for allowed single-step replacements
        adj = [0] * 128
        for c in range(128):
            adj[c] = 1 << c
        for old_c, new_c in mappings:
            adj[ord(old_c)] |= 1 << ord(new_c)

        # 2. For each ASCII character c, build an M-bit mask of positions j in sub
        # where sub[j] can transform into c
        sub_b = bytearray(sub.encode("ascii"))
        char_mask = [0] * 128
        for j, sc in enumerate(sub_b):
            allowed = adj[sc]
            bit_j = 1 << j
            while allowed:
                lsb = allowed & -allowed
                c = lsb.bit_length() - 1
                char_mask[c] |= bit_j
                allowed ^= lsb

        del adj, sub_b

        # 3. Bit-parallel Shift-And scan over s (C-speed big-int bit shifts)
        s_b = bytearray(s.encode("ascii"))
        target = 1 << (m - 1)
        state = 0
        for c in s_b:
            state = ((state << 1) | 1) & char_mask[c]
            if state & target:
                return True

        return False