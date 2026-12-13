import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    q = int(data[0])
    L, R = deque(), deque()  # 앞 절반(len = n // 2), 뒤 절반

    def fix():
        while len(L) > len(R):
            R.appendleft(L.pop())
        while len(R) > len(L) + 1:
            L.append(R.popleft())

    out = []
    i = 1
    for _ in range(q):
        c = data[i]
        if c in (b"1", b"2", b"3"):
            x = int(data[i + 1])
            i += 2
            if c == b"1":
                L.appendleft(x)
            elif c == b"2":
                R.appendleft(x)
            else:
                R.append(x)
            fix()
        else:
            i += 1
            if not L and not R:
                out.append(-1)
                continue
            if c == b"4":
                out.append(L.popleft() if L else R.popleft())
            elif c == b"5":
                out.append(L.pop() if len(L) == len(R) else R.popleft())
            else:
                out.append(R.pop())
            fix()
    rest = list(L) + list(R)
    out.append(len(rest))
    lines = [str(v) for v in out]
    if rest:
        lines.append(" ".join(map(str, rest)))
    sys.stdout.write("\n".join(lines) + "\n")

main()
