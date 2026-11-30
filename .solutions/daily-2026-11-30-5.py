import sys
def main():
    data = sys.stdin.buffer.read().split()
    r, c = int(data[0]), int(data[1])
    rows = data[2:2 + r]
    n = r * c
    wall = bytearray(n)
    spots = {}
    for i in range(r):
        row = rows[i]
        for j in range(c):
            ch = row[j]
            if ch == 35:  # '#'
                wall[i * c + j] = 1
            elif ch != 46:  # not '.'
                spots[chr(ch)] = i * c + j
    k = len(spots) - 1
    order = [spots['S']] + [spots[str(t)] for t in range(1, k + 1)]
    total = 0
    for a, b in zip(order, order[1:]):
        dist = [-1] * n
        dist[a] = 0
        q = [a]
        h = 0
        found = a == b
        while h < len(q) and not found:
            v = q[h]; h += 1
            dv = dist[v] + 1
            y, x = divmod(v, c)
            for w, ok in ((v - c, y > 0), (v + c, y < r - 1), (v - 1, x > 0), (v + 1, x < c - 1)):
                if ok and not wall[w] and dist[w] < 0:
                    dist[w] = dv
                    if w == b:
                        found = True
                        break
                    q.append(w)
        if dist[b] < 0:
            print(-1)
            return
        total += dist[b]
    print(total)
main()
