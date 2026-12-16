import sys

def main():
    data = sys.stdin.buffer.read().split()
    r, c = int(data[0]), int(data[1])
    g = b"".join(data[2:2 + r])
    total = r * c
    comp = [-1] * total
    sizes = []
    for st in range(total):
        if g[st] != 35 or comp[st] >= 0:
            continue
        cid = len(sizes)
        comp[st] = cid
        stack = [st]
        cnt = 0
        while stack:
            v = stack.pop()
            cnt += 1
            y, x = divmod(v, c)
            for w, ok in ((v - c, y > 0), (v + c, y < r - 1), (v - 1, x > 0), (v + 1, x < c - 1)):
                if ok and g[w] == 35 and comp[w] < 0:
                    comp[w] = cid
                    stack.append(w)
        sizes.append(cnt)
    orig = max(sizes, default=0)
    best, ways = 0, 0
    for v in range(total):
        if g[v] == 35:
            continue
        y, x = divmod(v, c)
        ids = set()
        if y > 0 and comp[v - c] >= 0: ids.add(comp[v - c])
        if y < r - 1 and comp[v + c] >= 0: ids.add(comp[v + c])
        if x > 0 and comp[v - 1] >= 0: ids.add(comp[v - 1])
        if x < c - 1 and comp[v + 1] >= 0: ids.add(comp[v + 1])
        s = 1 + sum(sizes[i] for i in ids)
        if s > best:
            best, ways = s, 1
        elif s == best:
            ways += 1
    if ways == 0:
        best = orig
    print(orig)
    print(best, ways)

main()
