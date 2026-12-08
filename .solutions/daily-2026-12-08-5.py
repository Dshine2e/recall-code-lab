import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    dq = deque(data[2:2 + n])
    pos = 2 + n
    rev = False
    rode = []
    for _ in range(q):
        cmd = data[pos]
        pos += 1
        if cmd == b"SWAP":
            rev = not rev
        elif cmd == b"RIDE":
            if dq:
                rode.append(dq.pop() if rev else dq.popleft())
        elif cmd == b"QUIT":
            if dq:
                if rev:
                    dq.popleft()
                else:
                    dq.pop()
        elif cmd == b"JOIN":
            x = data[pos]
            pos += 1
            if rev:
                dq.appendleft(x)
            else:
                dq.append(x)
        else:  # VIP
            x = data[pos]
            pos += 1
            if rev:
                dq.append(x)
            else:
                dq.appendleft(x)
    line1 = b" ".join(rode).decode() if rode else "NONE"
    rest = list(dq)
    if rev:
        rest.reverse()
    line2 = b" ".join(rest).decode() if rest else "EMPTY"
    sys.stdout.write(line1 + "\n" + line2 + "\n")

main()
