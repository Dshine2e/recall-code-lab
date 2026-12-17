import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = data[1:1 + n]
    q = int(data[1 + n])
    idx = 2 + n
    by_r = [[] for _ in range(n + 1)]
    for k in range(q):
        l, r = int(data[idx]), int(data[idx + 1])
        idx += 2
        by_r[r].append((l, k))
    tree = [0] * (n + 1)
    last = {}
    ans = [0] * q
    for i in range(1, n + 1):
        v = a[i - 1]
        p = last.get(v)
        if p is not None:
            j = p
            while j <= n:
                tree[j] -= 1
                j += j & -j
        last[v] = i
        j = i
        while j <= n:
            tree[j] += 1
            j += j & -j
        if by_r[i]:
            # 접두 합(i) 은 질의마다 같으므로 한 번만 구한다
            total = 0
            j = i
            while j > 0:
                total += tree[j]
                j -= j & -j
            for l, k in by_r[i]:
                s = 0
                j = l - 1
                while j > 0:
                    s += tree[j]
                    j -= j & -j
                ans[k] = total - s
    sys.stdout.write("\n".join(map(str, ans)) + "\n")


main()
