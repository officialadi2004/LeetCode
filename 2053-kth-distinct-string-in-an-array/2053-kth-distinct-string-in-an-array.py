class Solution(object):
    def kthDistinct(self, arr, k):
        n = len(arr)
        M = 2048          # Power of 2 >= 2 * max(n) for <= 0.5 load factor
        MASK = 2047
        keys = [0] * M
        counts = [0] * M
        slots = [0] * n

        # 1. Pack each string (len <= 5, 'a'-'z') into a unique 25-bit int and count
        for i in range(n):
            key = 0
            for ch in arr[i]:
                key = (key << 5) | (ord(ch) - 96)

            idx = (key * 2654435761) & MASK
            while keys[idx] != 0 and keys[idx] != key:
                idx = (idx + 1) & MASK

            keys[idx] = key
            counts[idx] += 1
            slots[i] = idx

        # 2. Find the kth element in original order with count == 1
        for i in range(n):
            if counts[slots[i]] == 1:
                k -= 1
                if k == 0:
                    return arr[i]

        return ""