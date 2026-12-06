class Solution(object):
    def validArrangement(self, pairs):
        E = len(pairs)
        if E == 1:
            return pairs

        # 1. Compress sparse endpoints [0..10^9] into dense IDs [0..V-1]
        vid = {}
        V = 0
        for u, v in pairs:
            if u not in vid:
                vid[u] = V
                V += 1
            if v not in vid:
                vid[v] = V
                V += 1

        # 2. Build flat linked-list graph (head, to, nxt) and net degree (out - in)
        head = [-1] * V
        to = [0] * E
        nxt = [-1] * E
        deg = [0] * V  # net out_degree - in_degree

        for e in range(E):
            u, v = pairs[e]
            ui = vid[u]
            vi = vid[v]
            to[e] = vi
            nxt[e] = head[ui]
            head[ui] = e
            deg[ui] += 1
            deg[vi] -= 1

        del vid

        # 3. Find Eulerian path start: vertex with out_deg - in_deg == 1 (else any edge start)
        start = 0
        for i in range(V):
            if deg[i] == 1:
                start = i
                break

        del deg

        # 4. Iterative Hierholzer's algorithm using flat stacks
        ans = [None] * E
        write = E - 1
        v_stk = [start]
        e_stk = [-1]

        while v_stk:
            u = v_stk[-1]
            e = head[u]
            if e != -1:
                head[u] = nxt[e]
                v_stk.append(to[e])
                e_stk.append(e)
            else:
                v_stk.pop()
                pe = e_stk.pop()
                if pe != -1:
                    ans[write] = pairs[pe]
                    write -= 1

        return ans