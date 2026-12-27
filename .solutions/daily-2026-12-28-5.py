import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    dq = deque(data[2:2 + n])
    pos = 2 + n
    flipped = False
    out = []
    for _ in range(q):
        c = data[pos]
        pos += 1
        if c == b"L" or c == b"R":
            x = data[pos]
            pos += 1
            left = (c == b"L") != flipped
            if left:
                dq.appendleft(x)
            else:
                dq.append(x)
        elif c == b"TL" or c == b"TR":
            if not dq:
                out.append(b"EMPTY")
            elif (c == b"TL") != flipped:
                out.append(dq.popleft())
            else:
                out.append(dq.pop())
        elif c == b"FLIP":
            flipped = not flipped
        else:  # ROT
            if dq:
                if not flipped:
                    dq.append(dq.popleft())
                else:
                    dq.appendleft(dq.pop())
    out.append(str(len(dq)).encode())
    if dq:
        items = list(dq)
        if flipped:
            items.reverse()
        out.append(b" ".join(items))
    sys.stdout.buffer.write(b"\n".join(out) + b"\n")

main()
