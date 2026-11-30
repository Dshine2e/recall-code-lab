import sys
def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    s = data[2]
    size = 1
    while size < n:
        size *= 2
    INF = 1 << 30
    S = [0] * (2 * size)
    M = [INF] * (2 * size)  # 빈 노드: 합 0, 최소 접두 합 +무한
    for i in range(n):
        v = 1 if s[i] == 40 else -1
        S[size + i] = v
        M[size + i] = v
    for i in range(size - 1, 0, -1):
        a, b = 2 * i, 2 * i + 1
        S[i] = S[a] + S[b]
        x = S[a] + M[b]
        M[i] = M[a] if M[a] < x else x
    out = []
    p = 3
    for _ in range(q):
        if data[p] == b"1":
            i = size + int(data[p + 1]) - 1
            p += 2
            v = -S[i]
            S[i] = v; M[i] = v
            i >>= 1
            while i:
                a = 2 * i
                S[i] = S[a] + S[a + 1]
                x = S[a] + M[a + 1]
                M[i] = M[a] if M[a] < x else x
                i >>= 1
        else:
            l = int(data[p + 1]) - 1 + size
            r = int(data[p + 2]) + size
            p += 3
            ls, lm = 0, INF
            rnodes = []
            while l < r:
                if l & 1:
                    x = ls + M[l]
                    if x < lm:
                        lm = x
                    ls += S[l]
                    l += 1
                if r & 1:
                    r -= 1
                    rnodes.append(r)
                l >>= 1; r >>= 1
            for node in reversed(rnodes):
                x = ls + M[node]
                if x < lm:
                    lm = x
                ls += S[node]
            low = lm if lm < 0 else 0
            out.append(-low + (ls - low))
    sys.stdout.write("\n".join(map(str, out)) + ("\n" if out else ""))
main()
