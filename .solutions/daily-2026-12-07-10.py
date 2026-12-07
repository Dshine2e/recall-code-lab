import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    h = [int(x) for x in data[1:1 + n]]
    vals = sorted(set(h))
    rank = {v: i + 1 for i, v in enumerate(vals)}
    a = [rank[x] for x in h]
    k = len(vals)

    def count_left(arr):
        # less[j] = j 왼쪽에서 arr[j] 보다 작은 수의 개수, greater[j] = 큰 수의 개수
        tree = [0] * (k + 1)
        less = [0] * n
        greater = [0] * n
        for j in range(n):
            x = arr[j]
            s = 0
            i = x - 1
            while i > 0:
                s += tree[i]
                i -= i & -i
            le = 0
            i = x
            while i > 0:
                le += tree[i]
                i -= i & -i
            less[j] = s
            greater[j] = j - le
            i = x
            while i <= k:
                tree[i] += 1
                i += i & -i
        return less, greater

    lless, lgreater = count_left(a)
    rless_rev, rgreater_rev = count_left(a[::-1])
    rless = rless_rev[::-1]
    rgreater = rgreater_rev[::-1]
    up = 0
    down = 0
    for j in range(n):
        up += lless[j] * rgreater[j]
        down += lgreater[j] * rless[j]
    print(up)
    print(down)


main()
