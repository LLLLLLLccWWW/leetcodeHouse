from collections import deque
class Solution:
    def finalString(self, s: str) -> str:
        buf: deque[str] = deque()
        rev = False

        for ch in s:
            if ch == "i":
                rev = not rev
            elif rev:
                buf.appendleft(ch)
            else:
                buf.append(ch)

        if rev:
            buf.reverse()

        return "".join(buf)
