class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        # 1. Assign unique virtual group IDs to ungrouped (-1) items
        g_cnt = m
        for i in range(n):
            if group[i] == -1:
                group[i] = g_cnt
                g_cnt += 1

        # Count total edges E to pre-allocate exact flat CSR arrays
        E = 0
        for deps in beforeItems:
            E += len(deps)

        # 2. Build flat linked-list graphs for items (i_*) and groups (g_*)
        i_head = [-1] * n
        i_to = [0] * E
        i_nxt = [-1] * E
        i_indeg = [0] * n

        g_head = [-1] * g_cnt
        g_to = [0] * E
        g_nxt = [-1] * E
        g_indeg = [0] * g_cnt

        ie = 0
        ge = 0
        for v in range(n):
            deps = beforeItems[v]
            if deps:
                i_indeg[v] = len(deps)
                gv = group[v]
                for u in deps:
                    # Item edge: u -> v
                    i_to[ie] = v
                    i_nxt[ie] = i_head[u]
                    i_head[u] = ie
                    ie += 1

                    # Inter-group edge: group[u] -> group[v]
                    gu = group[u]
                    if gu != gv:
                        g_to[ge] = gv
                        g_nxt[ge] = g_head[gu]
                        g_head[gu] = ge
                        g_indeg[gv] += 1
                        ge += 1

        # 3. Kahn's topological sort on groups using an in-place queue
        g_order = [g for g in range(g_cnt) if g_indeg[g] == 0]
        q_idx = 0
        while q_idx < len(g_order):
            gu = g_order[q_idx]
            q_idx += 1
            e = g_head[gu]
            while e != -1:
                gv = g_to[e]
                g_indeg[gv] -= 1
                if g_indeg[gv] == 0:
                    g_order.append(gv)
                e = g_nxt[e]

        if len(g_order) < g_cnt:
            return []

        del g_head, g_to, g_nxt, g_indeg

        # 4. Kahn's topological sort on items using an in-place queue
        i_order = [i for i in range(n) if i_indeg[i] == 0]
        q_idx = 0
        while q_idx < len(i_order):
            u = i_order[q_idx]
            q_idx += 1
            e = i_head[u]
            while e != -1:
                v = i_to[e]
                i_indeg[v] -= 1
                if i_indeg[v] == 0:
                    i_order.append(v)
                e = i_nxt[e]

        if len(i_order) < n:
            return []

        del i_head, i_to, i_nxt, i_indeg

        # 5. Bucket topologically sorted items by group using flat linked lists
        # Iterate i_order in reverse so head insertion preserves ascending topological order
        b_head = [-1] * g_cnt
        b_nxt = [-1] * n
        for idx in range(n - 1, -1, -1):
            u = i_order[idx]
            gu = group[u]
            b_nxt[u] = b_head[gu]
            b_head[gu] = u

        # 6. Emit final item list following g_order
        ans = [0] * n
        pos = 0
        for g in g_order:
            u = b_head[g]
            while u != -1:
                ans[pos] = u
                pos += 1
                u = b_nxt[u]

        return ans