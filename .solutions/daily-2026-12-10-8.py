import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    L = [int(x) for x in data[1:1 + 2 * n:2]]
    R = [int(x) for x in data[2:2 + 2 * n:2]]
    xs = sorted(set(L) | set(R))
    idx = {x: i for i, x in enumerate(xs)}
    m = len(xs) - 1  # 조각 j 는 [xs[j], xs[j+1])
    nxt = list(range(m + 1))  # nxt[j]: j 이상에서 아직 칠해지지 않은 첫 조각(m 은 끝 표시)

    def find(j):
        root = j
        while nxt[root] != root:
            root = nxt[root]
        while nxt[j] != root:
            nxt[j], j = root, nxt[j]
        return root

    ans = [0] * n
    for i in range(n - 1, -1, -1):
        a, b = idx[L[i]], idx[R[i]]
        j = find(a)
        total = 0
        while j < b:
            total += xs[j + 1] - xs[j]
            nxt[j] = j + 1
            j = find(j + 1)
        ans[i] = total
    sys.stdout.write('\n'.join(map(str, ans)) + '\n')


main()
