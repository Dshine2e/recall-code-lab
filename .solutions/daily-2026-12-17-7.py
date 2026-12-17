import sys
def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    ev = []
    p = 2
    for _ in range(n):
        s, e = int(data[p]), int(data[p + 1])
        p += 2
        ev.append((s, 1, 0))
        ev.append((e, 0, 0))
    for j in range(q):
        ev.append((int(data[p + j]), 2, j))
    ev.sort()
    ans = [0] * q
    cur = 0
    for _, kind, j in ev:
        if kind == 0:
            cur -= 1
        elif kind == 1:
            cur += 1
        else:
            ans[j] = cur
    sys.stdout.write("\n".join(map(str, ans)) + "\n")
main()
