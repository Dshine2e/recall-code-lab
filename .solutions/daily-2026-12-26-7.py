import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    g = data[1:1 + n]
    col = [False] * n
    d1 = [False] * (2 * n)
    d2 = [False] * (2 * n)
    pos = []
    first = None
    count = 0

    def go(r):
        nonlocal first, count
        if r == n:
            count += 1
            if first is None:
                first = [p + 1 for p in pos]
            return
        row = g[r]
        for c in range(n):
            if row[c] == '#' or col[c] or d1[r + c] or d2[r - c + n]:
                continue
            col[c] = d1[r + c] = d2[r - c + n] = True
            pos.append(c)
            go(r + 1)
            pos.pop()
            col[c] = d1[r + c] = d2[r - c + n] = False

    go(0)
    print(count)
    print(" ".join(map(str, first)) if first else -1)

main()
