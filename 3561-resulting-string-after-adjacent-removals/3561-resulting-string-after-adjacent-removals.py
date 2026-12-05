class Solution(object):
    def resultingString(self, s):
        buf = bytearray(s.encode("ascii"))
        top = 0

        for c in buf:
            if top:
                prev = buf[top - 1]
                d = c - prev if c >= prev else prev - c
                if d == 1 or d == 25:
                    top -= 1
                    continue
            buf[top] = c
            top += 1

        return buf[:top].decode("ascii")